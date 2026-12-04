from datetime import datetime

import cv2 as cv

cap = cv.VideoCapture(0)

frameNum = 0

if not cap.isOpened():
    print("Cannot open camera")
    exit() #noqa

frameSize = (int(cap.get(cv.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv.CAP_PROP_FRAME_HEIGHT)))
fourcc = cv.VideoWriter_fourcc(*'mp4v')

out = cv.VideoWriter("out.mp4", fourcc, 30.0, frameSize)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    frameNum += 1

    frame = cv.flip(frame, 1)
    cv.rectangle(frame, (10, 10), (300, 60), (255, 255, 255), -1)
    cv.rectangle(frame, (10, 10), (300, 60), (0, 0, 0), 1)
    cv.putText(frame, 'Frame Num: ' + str(frameNum), (20, 30), cv.FONT_HERSHEY_PLAIN, 1, (0, 0, 0))
    cv.putText(frame, 'Time: ' + datetime.now().strftime('%Y-%m-%d %H:%M:%S'), (20, 50), cv.FONT_HERSHEY_PLAIN, 1, (0, 0, 0))

    out.write(frame)
    cv.imshow("frame", frame)
    if cv.waitKey(1) == ord("q"):
        break

cap.release()
out.release()
cv.destroyAllWindows()
