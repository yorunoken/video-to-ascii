import sys
import cv2
import time
from src.args import get_args

def frame_to_ascii(frame, width, height, charset=None, is_console=True) -> str:
    if charset == None:
        charset = "@%#*+=-:. " # define charset
    
    # adjust height for console aspect ratio
    if is_console:
        height = max(1, int(height * 0.5))
    
    # grayscale and resize the frame
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    resized_frame = cv2.resize(gray, (width, height), interpolation=cv2.INTER_AREA)

    charset_len = len(charset)
    lines = []
    for row in range(height):
        line_chars = []
        for col in range(width):
            pixel = resized_frame[row, col]
            idx = int((pixel / 255) * (charset_len - 1))
            line_chars.append(charset[idx])
        lines.append("".join(line_chars))

    return "\n".join(lines)


def main():
    args = get_args()

    if not args.path:
        print("Please define -p")
        sys.exit(0)

    if not args.width:
        print("Please define -w")
        sys.exit(0)    

    if not args.height:
        print("Please define -H")
        sys.exit(0)         

    try:
        fps = float(args.fps)
        if fps <= 0:
            raise ValueError("fps must be positive")
    except Exception:
        print("-f must be a positive number (e.g. 30.0)")
        sys.exit(1)

    try:
        width = int(args.width)
        if width <= 0:
            raise ValueError("width must be positive")
    except Exception:
        print("-w must be a positive integer (e.g. 120)")
        sys.exit(1)

    try:
        height = int(args.height)
        if height <= 0:
            raise ValueError("height must be positive")
    except Exception:
        print("-H must be a positive integer (e.g. 60)")
        sys.exit(1)

    capture = cv2.VideoCapture(args.path)
    if not capture.isOpened():
        print("Couldn't open")
        return
    
    while capture.isOpened():
        ret, frame = capture.read()

        if not ret:
            break

        # create ascii and record time taken
        start_time = time.time()
        ascii_art = frame_to_ascii(frame, width, height)
        print("\033[H\033[2J", end="")
        print(ascii_art)
        end_time = time.time()
        processing_time = end_time - start_time

        # sleep the remaining time to simulate fps
        target_frame_time = 1.0 / fps
        sleep_time = max(0, target_frame_time - processing_time)
        
        if sleep_time > 0:
            time.sleep(sleep_time)
    
    capture.release()

if __name__ == "__main__":
    sys.exit(main())