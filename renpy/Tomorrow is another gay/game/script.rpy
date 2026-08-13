init:
    image main_menu = "bgs/main_menu.png"

    image black = "#000000"
    image white = "#ffffff"
    
    image sp_k = "sprites/keyi.png"
    image sp_l = "sprites/ljz.png"
    image sp_q = "sprites/sy.png"
    image sp_w = "sprites/wj.png"
    image sp_y = "sprites/yx.png"
    image sp_h = "sprites/xh.png"
    image sp_x = "sprites/ljx.png"
    image sp_c = "sprites/yc.png"

    # SPRITE POSITIONS
    $ right = Position(xpos=0.75, xanchor='center')
    $ left = Position(xpos=0.25, xanchor='center')

    $ right1 = Position(xpos=0.70, xanchor='center')
    $ left1 = Position(xpos=0.30, xanchor='center')

    $ right2 = Position(xpos=0.65, xanchor='center')
    $ left2 = Position(xpos=0.35, xanchor='center')

    $ right3 = Position(xpos=0.57, xanchor='center')
    $ left3 = Position(xpos=0.43, xanchor='center')

    $ right4 = Position(xpos=0.55, xanchor='center')
    $ left4 = Position(xpos=0.45, xanchor='center')

    $ p4_1 = Position(xpos=0.20, xanchor='center')
    $ p4_2 = Position(xpos=0.40, xanchor='center')
    $ p4_3 = Position(xpos=0.60, xanchor='center')
    $ p4_4 = Position(xpos=0.80, xanchor='center')

    $ p5_1 = Position(xpos=0.20, xanchor='center')
    $ p5_2 = Position(xpos=0.35, xanchor='center')
    $ p5_3 = Position(xpos=0.50, xanchor='center')
    $ p5_4 = Position(xpos=0.65, xanchor='center')
    $ p5_5 = Position(xpos=0.80, xanchor='center')

    $sniff  = Position(xpos=0.55, xanchor='center')
    $ p4_1a = Position(xpos=0.21, xanchor='center')
    $ p4_2a = Position(xpos=0.39, xanchor='center')
    $ p4_1b = Position(xpos=0.22, xanchor='center')
    $ p4_2b = Position(xpos=0.38, xanchor='center')
    $ p4_1c = Position(xpos=0.24, xanchor='center')
    $ p4_2c = Position(xpos=0.36, xanchor='center')

    $ p2_1 = Position(xpos=0.3333333333333333, xanchor='center')
    $ p2_2 = Position(xpos=0.6666666666666666, xanchor='center')

    $ p6_1 = Position(xpos=0.1428571428571429, xanchor='center')
    $ p6_2 = Position(xpos=0.2857142857142858, xanchor='center')
    $ p6_3 = Position(xpos=0.4285714285714287, xanchor='center')
    $ p6_4 = Position(xpos=0.5714285714285716, xanchor='center')
    $ p6_5 = Position(xpos=0.7142857142857145, xanchor='center')
    $ p6_6 = Position(xpos=0.8571428571428574, xanchor='center')

    #Groups of 3 and 3
    $ p7_1 = Position(xpos=0.11, xanchor='center')
    $ p7_2 = Position(xpos=0.25, xanchor='center')
    $ p7_3 = Position(xpos=0.38, xanchor='center')
    $ p7_4 = Position(xpos=0.44, xanchor='center')
    $ p7_5 = Position(xpos=0.62, xanchor='center')
    $ p7_6 = Position(xpos=0.76, xanchor='center')
    $ p7_7 = Position(xpos=0.90, xanchor='center')

    #Scoutmasters (2) on right
    $ p7_1a = Position(xpos=0.11, xanchor='center')
    $ p7_2a = Position(xpos=0.21, xanchor='center')
    $ p7_3a = Position(xpos=0.32, xanchor='center')
    $ p7_4a = Position(xpos=0.43, xanchor='center')
    $ p7_5a = Position(xpos=0.54, xanchor='center')
    $ p7_6a = Position(xpos=0.75, xanchor='center')
    $ p7_7a = Position(xpos=0.88, xanchor='center')

    #Group of 6 & Scoutmaster (1) on right
    $ p7_1b = Position(xpos=0.10, xanchor='center')
    $ p7_2b = Position(xpos=0.22, xanchor='center')
    $ p7_3b = Position(xpos=0.34, xanchor='center')
    $ p7_4b = Position(xpos=0.46, xanchor='center')
    $ p7_5b = Position(xpos=0.58, xanchor='center')
    $ p7_6b = Position(xpos=0.70, xanchor='center')
    $ p7_7b = Position(xpos=0.90, xanchor='center')

    #Scoutmasters (2) on left
    $ p7_1c = Position(xpos=0.14, xanchor='center')
    $ p7_2c = Position(xpos=0.27, xanchor='center')
    $ p7_3c = Position(xpos=0.46, xanchor='center')
    $ p7_4c = Position(xpos=0.57, xanchor='center')
    $ p7_5c = Position(xpos=0.68, xanchor='center')
    $ p7_6c = Position(xpos=0.79, xanchor='center')
    $ p7_7c = Position(xpos=0.89, xanchor='center')

    #Even across the screen
    $ p7_1d = Position(xpos=0.14, xanchor='center')
    $ p7_2d = Position(xpos=0.26, xanchor='center')
    $ p7_3d = Position(xpos=0.38, xanchor='center')
    $ p7_4d = Position(xpos=0.50, xanchor='center')
    $ p7_5d = Position(xpos=0.62, xanchor='center')
    $ p7_6d = Position(xpos=0.74, xanchor='center')
    $ p7_7d = Position(xpos=0.86, xanchor='center')

    #Villain Pose (Taiga's group of 3 on right)
    $ p8_1 = Position(xpos=0.08, xanchor='center')
    $ p8_2 = Position(xpos=0.19, xanchor='center')
    $ p8_3 = Position(xpos=0.30, xanchor='center')
    $ p8_4 = Position(xpos=0.41, xanchor='center')
    $ p8_5 = Position(xpos=0.50, xanchor='center')
    $ p8_6 = Position(xpos=0.70, xanchor='center')
    $ p8_7 = Position(xpos=0.80, xanchor='center')
    $ p8_8 = Position(xpos=0.89, xanchor='center')

    #Even across the screen
    $ p8_1a = Position(xpos=0.08, xanchor='center')
    $ p8_2a = Position(xpos=0.20, xanchor='center')
    $ p8_3a = Position(xpos=0.32, xanchor='center')
    $ p8_4a = Position(xpos=0.44, xanchor='center')
    $ p8_5a = Position(xpos=0.56, xanchor='center')
    $ p8_6a = Position(xpos=0.68, xanchor='center')
    $ p8_7a = Position(xpos=0.80, xanchor='center')
    $ p8_8a = Position(xpos=0.92, xanchor='center')

    #Even across the screen
    $ p9_1 = Position(xpos=0.05, xanchor='center')
    $ p9_2 = Position(xpos=0.15, xanchor='center')
    $ p9_3 = Position(xpos=0.27, xanchor='center')
    $ p9_4 = Position(xpos=0.39, xanchor='center')
    $ p9_5 = Position(xpos=0.50, xanchor='center')
    $ p9_6 = Position(xpos=0.62, xanchor='center')
    $ p9_7 = Position(xpos=0.74, xanchor='center')
    $ p9_8 = Position(xpos=0.86, xanchor='center')
    $ p9_9 = Position(xpos=0.95, xanchor='center')

    #Two groups of 5
    $ p10_1 = Position(xpos=0.08, xanchor='center')
    $ p10_2 = Position(xpos=0.17, xanchor='center')
    $ p10_3 = Position(xpos=0.25, xanchor='center')
    $ p10_4 = Position(xpos=0.33, xanchor='center')
    $ p10_5 = Position(xpos=0.41, xanchor='center')
    $ p10_6 = Position(xpos=0.61, xanchor='center')
    $ p10_7 = Position(xpos=0.69, xanchor='center')
    $ p10_8 = Position(xpos=0.77, xanchor='center')
    $ p10_9 = Position(xpos=0.85, xanchor='center')
    $ p10_10 = Position(xpos=0.93, xanchor='center')

    #Even
    $ p10_1a = Position(xpos=0.05, xanchor='center')
    $ p10_2a = Position(xpos=0.15, xanchor='center')
    $ p10_3a = Position(xpos=0.25, xanchor='center')
    $ p10_4a = Position(xpos=0.35, xanchor='center')
    $ p10_5a = Position(xpos=0.45, xanchor='center')
    $ p10_6a = Position(xpos=0.55, xanchor='center')
    $ p10_7a = Position(xpos=0.65, xanchor='center')
    $ p10_8a = Position(xpos=0.75, xanchor='center')
    $ p10_9a = Position(xpos=0.85, xanchor='center')
    $ p10_10a = Position(xpos=0.95, xanchor='center')

    $ p12_1 = Position(xpos=0.06, xanchor='center')
    $ p12_2 = Position(xpos=0.14, xanchor='center')
    $ p12_3 = Position(xpos=0.22, xanchor='center')
    $ p12_4 = Position(xpos=0.30, xanchor='center')
    $ p12_5 = Position(xpos=0.38, xanchor='center')
    $ p12_6 = Position(xpos=0.46, xanchor='center')
    $ p12_7 = Position(xpos=0.54, xanchor='center')
    $ p12_8 = Position(xpos=0.62, xanchor='center')
    $ p12_9 = Position(xpos=0.70, xanchor='center')
    $ p12_10 = Position(xpos=0.78, xanchor='center')
    $ p12_11 = Position(xpos=0.86, xanchor='center')
    $ p12_12 = Position(xpos=0.94, xanchor='center')    

    # 游戏的脚本可置于此文件中。

    # 声明此游戏使用的角色。颜色参数可使角色姓名着色。

    define k = Character("柯杙", color="#35ca07")
    define l = Character("陆景择", color="#f75e5e")
    define q = Character("漱玉", color="#ffc8c8")
    define w = Character("闻江", color="#6464f1")
    define y = Character("与详", color="#c8efff")
    define h = Character("邢欢", color="#ffc8ff")
    define x = Character("李诀行", color="#ceffc8")
    define c = Character("闫迟", color="#f3f716")
    define mys_k = Character("???", color="#35ca07")
    define mys_l = Character("???", color="#f75e5e")
    define mys_q = Character("???", color="#ffc8c8")
    define mys_w = Character("???", color="#6464f1")
    define mys_y = Character("???", color="#c8efff")
    define mys_h = Character("???", color="#ffc8ff")
    define mys_x = Character("???", color="#ceffc8")
    define mys_c = Character("???", color="#f3f716")

    define audio.scosun = "audio/mus/Scorching Sun.ogg"
    define audio.circ = "audio/mus/Circulation(loop).ogg"

# 游戏在此开始。
label start:
    jump chap1
