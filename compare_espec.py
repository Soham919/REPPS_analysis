import numpy as np
import cv2
import matplotlib.pyplot as plt
from skimage.draw import line 
from pathlib import Path
import os

disp = np.loadtxt("./REPPS_high_field_electron_dispersion.txt", skiprows=1)
y_val, x_val = disp[:,0], disp[:,1]
avg_p = 0.008373187 # pixel size in cm for shots after 6/27
avg_l = 7.0285056 # length of visible lanex strip after 6/27 in cm


def d(x):
    return np.interp(x, x_val, y_val)

try:
    fp = '/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/brightness/'
    f7_01_10 = '07_01_10' + '_sig_new.npz'
    f7_01_04 = '07_01_04' + '_sig_new.npz'
    f7_01_13 = '07_01_13' + '_sig_new.npz'
    f7_01_30 = '07_01_30' + '_sig_new.npz'
    f7_02_17 = '07_02_17' + '_sig_new.npz'
    f7_01_27 = '07_01_27' + '_sig_new.npz'
    f7_01_32 = '07_01_32' + '_sig_new.npz'
    f7_01_25 = '07_01_25' + '_sig_new.npz'
    f7_02_11 = '07_02_11' + '_sig_new.npz'
    f7_02_19 = '07_02_19' + '_sig_new.npz'
    f7_02_21 = '07_02_21' + '_sig_new.npz'
    f7_02_24 = '07_02_24' + '_sig_new.npz'
    f7_02_26 = '07_02_26' + '_sig_new.npz'
    f7_01_09 = '07_01_09' + '_sig_new.npz'
    #fn0 = '25_0630/scans/Scan024/IP2-CAM-1/Scan024_IP2-CAM-1_001.png'
    s7_01_10 = np.load(Path(fp)/f7_01_10)["msig"]
    s7_01_04 = np.load(Path(fp)/f7_01_04)["msig"]
    s7_01_13 = np.load(Path(fp)/f7_01_13)["msig"]
    s7_01_30 = np.load(Path(fp)/f7_01_30)["msig"]
    s7_02_17 = np.load(Path(fp)/f7_02_17)["msig"]
    s7_01_27 = np.load(Path(fp)/f7_01_27)["msig"]
    s7_01_32 = np.load(Path(fp)/f7_01_32)["msig"]
    s7_01_25 = np.load(Path(fp)/f7_01_25)["msig"]
    s7_02_11 = np.load(Path(fp)/f7_02_11)["msig"]
    s7_02_19 = np.load(Path(fp)/f7_02_19)["msig"]
    s7_02_21 = np.load(Path(fp)/f7_02_21)["msig"]
    s7_02_24 = np.load(Path(fp)/f7_02_24)["msig"]
    s7_02_26 = np.load(Path(fp)/f7_02_26)["msig"]
    s7_01_09 = np.load(Path(fp)/f7_01_09)["msig"]
  
    x_1 = np.linspace(0,avg_l, len(s7_01_10[2]))
    x_2 = np.linspace(0,avg_l, len(s7_01_04[2]))
    x_3 = np.linspace(0,avg_l, len(s7_01_13[2]))
    x7_01_30 = d(10*np.linspace(0,avg_l, len(s7_01_30[2])))
    x7_02_17 = d(10*np.linspace(0,avg_l, len(s7_02_17[2])))
    x7_01_27 = d(10*np.linspace(0,avg_l, len(s7_01_27[2])))
    x7_01_32 = d(10*np.linspace(0,avg_l, len(s7_01_32[2])))
    x7_01_25 = d(10*np.linspace(0,avg_l, len(s7_01_25[2])))
    x7_02_11 = d(10*np.linspace(0,avg_l, len(s7_02_11[2])))
    x7_02_19 = d(10*np.linspace(0,avg_l, len(s7_02_19[2])))
    x7_02_21 = d(10*np.linspace(0,avg_l, len(s7_02_21[2])))
    x7_02_24 = d(10*np.linspace(0,avg_l, len(s7_02_24[2])))
    x7_02_26 = d(10*np.linspace(0,avg_l, len(s7_02_26[2])))
    x7_01_09 = d(10*np.linspace(0,avg_l, len(s7_01_09[2])))
    print(x_1[-1])
    x_1 = d(10*x_1)
    x_2 = d(10*x_2)
    x_3 = d(10*x_3)

    print(d(11.588))
    x1 = np.arange(len(s7_01_10))
    x2 = np.arange(len(s7_01_04))
    x3 = np.arange(len(s7_01_13))
    #img = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
    #plt.ion()
    # fig, ax = plt.subplots()
    # cax = ax.plot(arr)
    # 5 mg 20 um
    # plt.plot(x_1, s7_01_10[2],color='gold',linestyle='-', label='7_01_10')
    # plt.plot(x_2, s7_01_04[2],color='gold',linestyle='--', label='7_01_04')
    # plt.plot(x_3, s7_01_13[2],color='gold',linestyle=':', label='7_01_13')

    # 10 mg 20 um
    # plt.plot(x7_01_30, s7_01_30[2],color='fuchsia',linestyle='-', label='7_01_30')
    # plt.plot(x7_02_17, s7_02_17[2],color='fuchsia',linestyle=':', label='7_02_17')

    # # 15 mg 20 um
    # plt.plot(x7_02_19, s7_02_19[2],color='turquoise',linestyle='-', label='7_02_19')
    # plt.plot(x7_02_21, s7_02_21[2],color='turquoise',linestyle=':', label='7_02_21')

    # # 10 mg 60 um
    # plt.plot(x7_01_25, s7_01_25[2],color='fuchsia',linestyle='-', label='7_01_25')
    # plt.plot(x7_02_11, s7_02_11[2],color='fuchsia',linestyle=':', label='7_02_11')

    # # 10 mg 100 um
    plt.plot(x7_01_27, s7_01_27[2],color='fuchsia',linestyle='-', label='7_01_27')
    plt.plot(x7_01_32, s7_01_32[2],color='fuchsia',linestyle=':', label='7_01_32')

    # 15 mg 60 um
    # plt.plot(x7_02_24, s7_02_24[2],color='turquoise',linestyle='-', label='7_02_24')
    # plt.plot(x7_02_26, s7_02_26[2],color='turquoise',linestyle=':', label='7_02_26')




    #plt.plot(x3, y3, label='100 um')
    plt.xlabel("E (MeV)")
    plt.ylabel("Signal(arb. units)")
    plt.legend()
    plt.title('47 J on 60 um channel for different densities')
    plt.show()
    plt.savefig("/Users/soham/Documents/Quick Access/LBNL_BellaExp_6_2025/REPPS_analysis/plots/60um_diffdens.png")
    #cbar = fig.colorbar(cax, ax=ax)

except FileNotFoundError:
    print("Error: Image file not found. Please check the path.")