import numpy as np
import cv2
import matplotlib.pyplot as plt
from skimage.draw import line 
import os
from pathlib import Path
import matlab.engine

date = input("Which day do you want to look at?\n")
month, day = date.split('/')
shot_scan = input("Which scan is the shot in?\n")
test_scan = input("Which scan is the test scan?\n")
if month=="07":
    m = "July"
elif month=="06":
    m = "June"

try:
    fp = f'/Volumes/PortableSSD/{m}_data/'
    fn_shot = f'{month}_{day}_{shot_scan}'
    fn_test = f'{month}_{day}_{test_scan}'
    fn0_shot = f'25_{month}{day}/scans/Scan0{shot_scan}/IP2-CAM-1/Scan0{shot_scan}_IP2-CAM-1_001.png'
    fn0_test = f'25_{month}{day}/scans/Scan0{test_scan}/IP2-CAM-1/Scan0{test_scan}_IP2-CAM-1_001.png'
    filepath = [Path(fp)/fn0_shot, Path(fp)/fn0_test]
    img = []
    eng = matlab.engine.start_matlab()
    for i in range(len(filepath)):
        buff  = eng.f12bitPngOpnV04(str(filepath[i]))
        img.append(np.array(buff))  

    pp_img = eng.fTonyBgV01(img[0],img[1])
    img.append(np.array(pp_img))
    eng.quit()
    ## Get dispersion fn
    disp = np.loadtxt("./REPPS_high_field_electron_dispersion.txt", skiprows=1)
    y_val, x_val = disp[:,0], disp[:,1]

    def d(x):
        return np.interp(x, x_val, y_val)

    ## See and adjust data
    plt.ion()
    fig, ax = plt.subplots(1,2,figsize=(10,6))
    cax = []
    for i in range(2):
        cax.append(ax[i].imshow(img[i], cmap='plasma'))
        cbar = fig.colorbar(cax[i], ax=ax[i], shrink=0.6, aspect=20)
    
    ax[0].set_title(f'Shot scan {fn_shot}')
    ax[1].set_title(f'Test scan {fn_test}')
        
    while True:
        vmin, vmax = cax[0].get_clim()
        io = input(f"Adjust color bar limits for shot scan? [{vmin},{vmax}] \n")
        if io == "":
            break
        a_str, b_str = io.split(',')
        a = int(a_str.strip())
        b = int(b_str.strip())
        for i in range(2):
            cax[i].set_clim(a, b)
        fig.canvas.draw()
        plt.pause(0.001)
    fp1 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/signal+bg'
    fn1 = fn_shot + '_sig_bg.png'
    filepath1 = Path(fp1)/fn1
    fig.savefig(filepath1)

except FileNotFoundError:
    print("Error: Image file not found. Please check the path.")
except Exception as e:
    print(f"An error occurred: {e}")


avg_p = 0.008373187 # pixel size in cm for shots after 6/27 from pix_size_avg.py
avg_l = 7.0285056 # length of visible lanex strip after 6/27 in cm from pix_size_avg.py

print("Please click 4 points on the shot scan...")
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
aligned_crop = []
for i in range(3):
    aligned_crop.append(cv2.warpPerspective(img[i], M, (width, height)))
    aligned_crop[i] = aligned_crop[i].T
plt.cla()
plt.ion()
#fig, ax = plt.subplots(1,2, figsize=(12,8))
# fig, ax = plt.subplots()
# cax = []
# for i in range(2):
#     cax.append(ax[i].imshow(aligned_crop[i],cmap='plasma'))
#     cbar = fig.colorbar(cax[i], ax=ax[i])
# while True:
#     vmin, vmax = cax[0].get_clim()
#     a, b = vmin, vmax
#     io = input(f"Adjust color bar limits? [{vmin},{vmax}] \n")
#     if io == "":
#         break
#     a_str, b_str = io.split(',')
#     a = int(a_str.strip())
#     b = int(b_str.strip())
#     for i in range(2):
#         cax[i].set_clim(a, b)
#     fig.canvas.draw()
#     plt.pause(0.001)

plt.ion()
fig, ax = plt.subplots(figsize=(12,8))
cax = ax.imshow(aligned_crop[2],cmap='plasma')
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
    theta = input(f'\nRotate the figures by \u03F4(degrees) along the centre?:')
    if theta == "":
        break
    theta = float(theta.strip())
    #theta = np.deg2rad(theta)
    (h, w) = rotated_img[2].shape[:2]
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
    for i in range(3):
        rotated_img[i] = cv2.warpAffine(rotated_img[i], M, (new_w, new_h))
    # Show result
    plt.close()    
    plt.cla()
    plt.ion()
    # fig, ax = plt.subplots(1,2, figsize=(12,8))
    # for i in range(2):
    #     cax[i] = ax[i].imshow(rotated_img[i],cmap='plasma', vmin = a, vmax = b)
    #     cbar = fig.colorbar(cax[i], ax=ax[i]) 
    # fig.canvas.draw()
    # plt.pause(0.001)
    fig, ax = plt.subplots(figsize=(12,8))
    cax = ax.imshow(rotated_img[2],cmap='plasma', vmin = a, vmax = b)
    cbar = fig.colorbar(cax, ax=ax) 
    fig.canvas.draw()
    plt.pause(0.001)

print("Please click on the start of the signal...")
pt = plt.ginput(1, timeout=0)  # Blocks until you click 1 point
pt = np.array(pt,dtype='int32')
x, y = pt[0,0], pt[0,1]
# print("Please click on y-position of the background...")
# ptbg = plt.ginput(1, timeout=0)  # Blocks until you click 1 point
# ptbg = np.array(ptbg,dtype='int32')
# xbg, ybg = ptbg[0,0], ptbg[0,1]
plt.ioff()
s_width = 7
s_length = int(avg_l/avg_p)  #int(len(rotated_img[0,:])-x)
xl, xr = x, x+s_length
#yu, yd, yubg, ydbg = y + s_width, y - s_width, ybg + s_width, ybg - s_width
yu, yd = y + s_width, y - s_width
plt.close()
#plt.ion()
# fig, ax = plt.subplots(1,2,figsize=(12,8))
# for i in range(2):
#     cax[i] = ax[i].imshow(rotated_img[i],cmap='plasma',vmin = a, vmax = b)
#     cbar = fig.colorbar(cax[i], ax=ax[i]) 
#     # Draw dotted rectangle lines
#     ax[i].plot([xl, xr], [yu, yu], 'k:', linewidth=1)  # top
#     ax[i].plot([xl, xr], [yd, yd], 'k:', linewidth=1)  # bottom
#     #ax[i].plot([xl, xr], [yubg, yubg], 'r:', linewidth=1)  # top bg
#     #ax[i].plot([xl, xr], [ydbg, ydbg], 'r:', linewidth=1)  # bottom bg
#     ax[i].set_xlabel('Point index along strip')
#     ax[i].set_ylabel('Point index across strip')

# ax[0].set_title(f"Shot scan {fn_shot}")
# ax[1].set_title(f"Test scan {fn_test}")
fig, ax = plt.subplots(figsize=(12,8))
cax = ax.imshow(rotated_img[2],cmap='plasma',vmin = a, vmax = b)
cbar = fig.colorbar(cax, ax=ax) 
# Draw dotted rectangle lines
ax.plot([xl, xr], [yu, yu], 'k:', linewidth=1)  # top
ax.plot([xl, xr], [yd, yd], 'k:', linewidth=1)  # bottom
#ax[i].plot([xl, xr], [yubg, yubg], 'r:', linewidth=1)  # top bg
#ax[i].plot([xl, xr], [ydbg, ydbg], 'r:', linewidth=1)  # bottom bg
ax.set_xlabel('Point index along strip')
ax.set_ylabel('Point index across strip')
ax.set_title(f"Shot scan {fn_shot}")
plt.tight_layout()
plt.show(block=False)
fp1 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/lanex_strip/'
fn1 = fn_shot + '_lanex_strip.png'
filepath1 = Path(fp1)/fn1
fig.savefig(filepath1)

msig = []
mbg = []
for i in range(3):
    signal = rotated_img[i][yd:yu, xl:xr]
    msig.append(np.mean(signal,axis=0))
    #bg = rotated_img[i][ydbg:yubg, xl:xr]
    #mbg.append(np.mean(bg,axis=0))
fp2 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/brightness/'
fn2 = fn_shot + '_sig_new.npz'
filepath2 = Path(fp2)/fn2
#np.savez(filepath2, msig=msig, mbg = mbg)
np.savez(filepath2, msig=msig)

## Plot pixel values, this was for just brightness calculation

# fig1, ax1 = plt.subplots()
# ax1.plot(msig)
# ax1.set_title('36 J on 20 um (5 mg/cc)')
# ax1.set_xlabel('Point index along strip')
# ax1.set_ylabel('Px val')

## Plot spectrum, this is for spectrum calculation

x_Mev = np.linspace(0,avg_l, len(msig))

# fig1, ax1 = plt.subplots(2,2, figsize=(10,10))
# ax1[0, 0].plot(msig[0])
# ax1[0, 0].set_title('Shot scan lanex')
# ax1[0, 0].set_xlabel('x (px)')
# ax1[0, 0].set_ylabel('Px val')

# ax1[0, 1].plot(mbg[0])
# ax1[0, 1].set_title('Shot scan groove')
# ax1[0, 1].set_xlabel('x (px)')
# ax1[0, 1].set_ylabel('Px value')

# ax1[1, 0].plot(msig[1])
# ax1[1, 0].set_title('Test scan lanex')
# ax1[1, 0].set_xlabel('x (px)')
# ax1[1, 0].set_ylabel('Px value')

# ax1[1, 1].plot(mbg[1])
# ax1[1, 1].set_title('Test scan groove')
# ax1[1, 1].set_xlabel('x (px)')
# ax1[1, 1].set_ylabel('Px value')

fig1, ax1 = plt.subplots(1,3, figsize=(18,6))
ax1[0].plot(msig[0])
ax1[0].set_title('Shot scan raw')
ax1[0].set_xlabel('x (px)')
ax1[0].set_ylabel('Px val')

ax1[1].plot(msig[1])
ax1[1].set_title('Test scan')
ax1[1].set_xlabel('x (px)')
ax1[1].set_ylabel('Px value')

ax1[2].plot(msig[2])
ax1[2].set_title('Shot scan corrected')
ax1[2].set_xlabel('x (px)')
ax1[2].set_ylabel('Px value')

fig1.suptitle(f"{fn_shot} 47.5 J on 60 um (15 mg/cc)", fontsize=16)
plt.show()
fp3 = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/brightness/'
fn3 = fn_shot + '_corrected.png'
filepath3 = Path(fp3)/fn3
fig1.savefig(Path(fp3)/fn3)