import numpy as np
import cv2
import matplotlib.pyplot as plt
from skimage.draw import line 
import os

try:
    fp = '/Volumes/PortableSSD/July_data/'
    fn = '7_01_04'
    fn0 = '25_0701/scans/Scan004/IP2-CAM-1/Scan004_IP2-CAM-1_001.png'
    filepath = os.path.join(fp, fn0)
    img = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
    ## Get dispersion fn
    disp = np.loadtxt("./REPPS_high_field_electron_dispersion.txt", skiprows=1)
    y_val, x_val = disp[:,0], disp[:,1]

    def d(x):
        return np.interp(x, x_val, y_val)

    ## See and adjust data
    plt.ion()
    fig, ax = plt.subplots()
    cax = ax.imshow(img, cmap='plasma')
    cbar = fig.colorbar(cax, ax=ax)
    while True:
        vmin, vmax = cax.get_clim()
        io = input(f"Adjust color bar limits? [{vmin},{vmax}] \n")
        if io == "":
            break
        a_str, b_str = io.split(',')
        a = int(a_str.strip())
        b = int(b_str.strip())
        cax.set_clim(a, b)
        fig.canvas.draw()
        plt.pause(0.001)

except FileNotFoundError:
    print("Error: Image file not found. Please check the path.")
except Exception as e:
    print(f"An error occurred: {e}")


avg_p = 0.008373187 # pixel size in cm for shots after 6/27
avg_l = 7.0285056 # length of visible lanex strip after 6/27 in cm

print("Please click 4 points on the plot...")
pts = plt.ginput(4, timeout=0)  # Blocks until you click 4 points
pts = np.array(pts, dtype = 'float32')
plt.ioff()
plt.close()
# Compute lengths of the sides
width  = int(np.linalg.norm(pts[1]-pts[0]))
height = int(np.linalg.norm(pts[3]-pts[0]))

dst_pts = np.array([
    [0, 0],
    [width - 1, 0],
    [width - 1, height - 1],
    [0, height - 1]
], dtype='float32')

# Compute perspective transform (warp) to align side 0-1 horizontally
M = cv2.getPerspectiveTransform(pts, dst_pts)
aligned_crop = cv2.warpPerspective(img, M, (width, height))
aligned_crop = aligned_crop.T
plt.cla()
plt.ion()
fig, ax = plt.subplots(figsize=(12,4))
cax = ax.imshow(aligned_crop,cmap='plasma')
cbar = fig.colorbar(cax, ax=ax)
while True:
    vmin, vmax = cax.get_clim()
    a, b = vmin, vmax
    io = input(f"Adjust color bar limits? [{vmin},{vmax}] \n")
    if io == "":
        break
    a_str, b_str = io.split(',')
    a = int(a_str.strip())
    b = int(b_str.strip())
    cax.set_clim(a, b)
    fig.canvas.draw()
    plt.pause(0.001)

#cbar = fig.colorbar(cax, ax=ax)
rotated_img = aligned_crop
while True:
    theta = input(f'\nRotate the figure by \u03F4(degrees) along the centre?:')
    if theta == "":
        break
    theta = float(theta.strip())
    #theta = np.deg2rad(theta)
    (h, w) = rotated_img.shape[:2]
    # Define rotation center and angle
    center = (w//2, h//2)
    # Get rotation matrix
    M = cv2.getRotationMatrix2D(center, theta, scale=1.0)
    cos = np.abs(M[0, 0])
    sin = np.abs(M[0, 1])
    new_w = int((h * sin) + (w * cos))
    new_h = int((h * cos) + (w * sin))

    # Adjust translation
    M[0, 2] += (new_w / 2) - center[0]
    M[1, 2] += (new_h / 2) - center[1]  
    # Rotate image
    rotated_img = cv2.warpAffine(rotated_img, M, (new_w, new_h))
    # Show result
    plt.cla()
    plt.ion()
    fig, ax = plt.subplots()
    cax = ax.imshow(rotated_img,cmap='plasma', vmin = a, vmax = b)
    cbar = fig.colorbar(cax, ax=ax) 
    fig.canvas.draw()
    plt.pause(0.001)

print("Please click on the start of the signal...")
pt = plt.ginput(1, timeout=0)  # Blocks until you click 1 point
pt = np.array(pt,dtype='int32')
x, y = pt[0,0], pt[0,1]
print("Please click on y-position of the background...")
ptbg = plt.ginput(1, timeout=0)  # Blocks until you click 1 point
ptbg = np.array(ptbg,dtype='int32')
xbg, ybg = ptbg[0,0], ptbg[0,1]
plt.ioff()
s_width = 7
s_length = int(avg_l/avg_p)  #int(len(rotated_img[0,:])-x)
xl, xr = x, x+s_length
yu, yd, yubg, ydbg = y + s_width, y - s_width, ybg + s_width, ybg - s_width
plt.close()
#plt.ion()
fig, ax = plt.subplots(figsize=(12,4))
cax = ax.imshow(rotated_img,cmap='plasma',vmin = a, vmax = b)
cbar = fig.colorbar(cax, ax=ax) 
# Draw dotted rectangle lines
ax.plot([xl, xr], [yu, yu], 'k:', linewidth=1)  # top
ax.plot([xl, xr], [yd, yd], 'k:', linewidth=1)  # bottom
ax.plot([xl, xr], [yubg, yubg], 'r:', linewidth=1)  # top bg
ax.plot([xl, xr], [ydbg, ydbg], 'r:', linewidth=1)  # bottom bg
ax.set_title(fn)
ax.set_xlabel('Point index along strip')
ax.set_ylabel('Point index across strip')
plt.tight_layout()
plt.show(block=False)
fp1 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/'
fn1 = fn + '_lanex.png'
filepath1 = os.path.join(fp1, fn1)
fig.savefig(filepath1)

signal = rotated_img[yd:yu, xl:xr]
msig = np.mean(signal,axis=0)
bg = rotated_img[ydbg:yubg, xl:xr]
mbg = np.mean(bg,axis=0)
fp2 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/spectrum/'
fn2 = fn + '_spectrum.npy'
filepath2 = os.path.join(fp2, fn2)
np.save(filepath2, msig)

## Plot pixel values, this was for just brightness calculation

# fig1, ax1 = plt.subplots()
# ax1.plot(msig)
# ax1.set_title('36 J on 20 um (5 mg/cc)')
# ax1.set_xlabel('Point index along strip')
# ax1.set_ylabel('Px val')

## Plot spectrum, this is for spectrum calculation

x_Mev = np.linspace(0,avg_l, len(msig))

fig1, ax1 = plt.subplots(1,2, figsize=(10,4))
ax1[0].plot(x_Mev,msig)
ax1[0].set_title('Signal along lanex')
ax1[0].set_xlabel('x (cm)')
ax1[0].set_ylabel('Px val')

ax1[1].plot(x_Mev,mbg)
ax1[1].set_title('Bg along lanex')
ax1[1].set_xlabel('x (cm)')
ax1[1].set_ylabel('Px value')
fig1.suptitle("47.5 J on 20 um (15 mg/cc)", fontsize=16)
plt.show()
fp3 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/spectrum/'
fn3 = fn + '_spectrum.png'
filepath3 = os.path.join(fp3, fn3)
fig1.savefig(filepath3)