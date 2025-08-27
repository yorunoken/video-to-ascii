import argparse

def get_args():
    parser = argparse.ArgumentParser(description="Hello")

    # define args
    parser.add_argument("-p", "--path", help="The path of the video file. (eg. /dev/video10, /home/yorunoken/Downloads/test.mp4)")
    parser.add_argument("-w", "--width", help="Width of the video")
    parser.add_argument("-H", "--height", help="Height of the video")
    parser.add_argument("-f", "--fps", type=float, default=30.0, help="Target framerate (frames per second)")

    return parser.parse_args()
