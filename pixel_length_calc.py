import matplotlib.pyplot as plt
import cv2
from PIL import Image
import pillow_heif
import numpy as np

def dist(pt1, pt2):
    x1,y1 = pt1[0],pt1[1]
    x2,y2 = pt2[0],pt2[1]
    l = ((y2-y1)**2 + (x2-x1)**2)**(0.5)
    return l

pillow_heif.register_heif_opener()
img_1 = cv2.imread("/Volumes/PortableSSD/June_data/25_0627/scans/Scan005/IP2-CAM-1/Scan005_IP2-CAM-1_001.png", cv2.IMREAD_GRAYSCALE)
#img_2 = cv2.imread("/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_calibration_1.png", cv2.IMREAD_GRAYSCALE)
img_2 = Image.open("/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/IMG_6578.HEIC").convert("RGB")
plt.ion()
fig, ax = plt.subplots()
cax = ax.imshow(img_1, cmap='plasma')
cbar = fig.colorbar(cax, ax=ax)

pts = plt.ginput(4,timeout=0)
pts = np.array(pts, dtype='float32')

w = dist(pts[0],pts[1])
l = dist(pts[2],pts[3])

# pixel size and sanity check of strip length
epps_width = 2.05 # cm
pix_size = epps_width/w # size of each pixel side
lanex_length = l*pix_size
print("length of the lanex",lanex_length)
print("pixel size = ",pix_size)
print("coordinates of the start and end of lanex",pts[2],pts[3])
#plt.ion()  # Interactive mode ON

#fig, ax = plt.subplots()
#line, = ax.plot([], [], 'bo-')

#x_data = []
#y_data = []

#ax.set_xlim(0, 10)
#ax.set_ylim(0, 10)

# while True:
#     user_input = input("Enter a new point as x,y (or 'q' to quit): ")
#     if user_input.lower() == 'q':
#         break
#     try:
#         x_str, y_str = user_input.split(',')
#         x, y = float(x_str.strip()), float(y_str.strip())

#         x_data.append(x)
#         y_data.append(y)

#         line.set_data(x_data, y_data)
#         ax.relim()
#         ax.autoscale_view()

#         fig.canvas.draw()
#         plt.pause(0.01)
#         #fig.canvas.flush_events()
#     except Exception as e:
#         print(f"Invalid input: {e}")

# # After done, block and keep plot open
# plt.ioff()
# plt.show()