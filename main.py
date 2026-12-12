import cv2
from ultralytics import YOLO


def main():
    # Pre-trained YOLOv8 nano model load kar rahe hain (fast aur lightweight hai)
    model = YOLO("yolov8n.pt")

    # Video source:
    # Webcam ke liye: source = 0
    # Video file ke liye: source = "data/sample.mp4"
    source = "data/sample.mp4"

    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        print("Error: Video source open nahi ho saka. Webcam ya video path check karein.")
        return

    print("Tracking shuru ho gayi hai. Band karne ke liye 'q' press karein.")

    while True:
        success, frame = cap.read()
        if not success:
            print("Video khatam ho gayi ya frame read nahi ho saka.")
            break

        # Object detection + tracking ek saath chal raha hai
        results = model.track(frame, persist=True)

        # Boxes, labels aur tracking IDs frame par draw kar rahe hain
        annotated_frame = results[0].plot()

        # Live result window show kar rahe hain
        cv2.imshow("VisionTrack AI - Object Detection & Tracking", annotated_frame)

        # 'q' key dabane par loop break ho jayega
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()