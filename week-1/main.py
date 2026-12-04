from datetime import datetime
from pathlib import Path

import cv2 as cv

while True:
    try:
        print("Select video Feed\n 1.Video\n 2.Camera")
        feed = int(input("Select Feed(1/2): "))
        if feed in (1, 2):
            break
    except ValueError:
        print("Invalid Input")

if feed == 1:
    while True:
        rawPath = input("Enter the video path: ").strip(' "\'')
        if not rawPath:
            print("Input cannot be empty. Please try again.")
            continue

        filePath = Path(rawPath)

        if filePath.is_file():
            filePath = filePath.resolve()
            break
        else:
            print("File not found or path is a folder. Please enter a valid file path.")

    cap = cv.VideoCapture(str(filePath))
    if not cap.isOpened():
        print("Cannot open video")
        exit()  # noqa: PLR1722
else:
    cap = cv.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera")
        exit()  # noqa: PLR1722

frameNum = 0

frameSize = (int(cap.get(cv.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv.CAP_PROP_FRAME_HEIGHT)))
fps = cap.get(cv.CAP_PROP_FPS) if feed == 1 else 30.0
if fps <= 0:
    fps = 30.0

fourcc = cv.VideoWriter_fourcc(*'mp4v')
out_path = str(Path(__file__).resolve().parent / "out.mp4")
out = cv.VideoWriter(out_path, fourcc, fps, frameSize)

while True:
    ret, frame = cap.read()

    if not ret:
        if feed == 1:
            print("Finished processing video.")
        else:
            print("Camera disconnected or failed to grab frame.")
        break


    frameNum += 1

    frame = cv.flip(frame, 1) if feed == 2 else frame
    cv.rectangle(frame, (10, 10), (300, 60), (255, 255, 255), -1)
    cv.rectangle(frame, (10, 10), (300, 60), (0, 0, 0), 1, cv.LINE_AA)
    cv.putText(frame, f"Frame Num: {frameNum}", (20, 30), cv.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1, cv.LINE_AA)
    cv.putText(frame, f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", (20, 50), cv.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1, cv.LINE_AA)

    out.write(frame)
    cv.imshow("frame", frame)
    if cv.waitKey(1) == ord("q"):
        break

cap.release()
out.release()
cv.destroyAllWindows()
