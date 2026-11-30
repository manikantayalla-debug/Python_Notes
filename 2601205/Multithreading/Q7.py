import threading
import time


def download_file():
    print("Downloading file...")
    time.sleep(4)
    print("File download completed!")

def send_email():
    print("Sending email...")
    time.sleep(2)
    print("Email sent!")

def generate_report():
    print("Generating report....")
    time.sleep(3)
    print("Report generated!")

t1 = threading.Thread(target=download_file)
t2 = threading.Thread(target=send_email)
t3 = threading.Thread(target=generate_report)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()