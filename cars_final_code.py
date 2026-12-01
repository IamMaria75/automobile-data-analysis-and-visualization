import fontstyle
import pandas as pd
from tabulate import tabulate
import turtle as t
import matplotlib.pyplot as plt
import seaborn as sns
#TABULATING THE DATA
c1=pd.read_csv('C:/Users/mohit/OneDrive/Desktop/CARS/cars.csv',index_col='sno')
ct1=tabulate(c1,headers='keys',tablefmt='simple')
tv1="2023'S MOST POPULAR CAR CHOICES"
cdata=pd.read_csv('C:/Users/mohit/OneDrive/Desktop/CARS/cars.csv')
df=pd.DataFrame(cdata)
t11=fontstyle.apply(tv1,'italic/underline/GREEN_BG')
p1=t11.center(150)
print(p1)

t2="""Get ready to buckle up for a ride into the future as we
unveil the hot wheels and groundbreaking innovations that
fueled the automotive 
frenzy in 2023 – a year that saw cars not just sold, but
celebrated as icons of style, performance, and cutting-
edge technology!"""
t12=fontstyle.apply(t2,'blink')
p2=t12.center(120)
print(p2)
#START OF THE MENU DRIVE
print()
while True:
    print("\n"
        "                       🔴Rev up your curiosity with the keys to a thrilling adventure!                 \n" 
        "                                        Choose your path wisely:       \n"
        " 🔴a. Discover the elite roster of top cars that ruled 2023.                                           \n"
        " 🔴b. Immerse yourself in the visually stunning world of data through graphical representation.        \n"
        " 🔴c. Hit the brakes and gracefully exit. The choice is yours!                                         \n"
    "\n")
    ch = input('🟡Rev up your choice and hit the road by entering your preferred destination:(a/b/c):')
    print()
    if ch == 'a':
        print('-'*100)
        print('Car company brands')
        print('-' * 100)
        r=pd.DataFrame(c1.Company.unique())
        tb1=tabulate(r,headers='keys',tablefmt='simple')
        print(tb1)
        while True:
            ch1 = input(
                "      🟢Handpick the company car models you wish to admire     \n"
                "                               or                              \n"          
                "       gracefully type 'b' to exit the automotive spectacle.   \n" 
                "                     Your journey, your choice!       \n"
                "\n"
                )
            print()
            if ch1.lower() == 'audi':
                t11 = fontstyle.apply(
                    "                 AUDI                  \n"
                    "    where horsepower meets excellence,\n" 
                    "      and performance takes the lead!  \n"
                    "\n",'bold/underline/BLUE_BG')
                print(t11)
                print()
                print(c1.loc[1:5,'car_name'])
                while True:
                    print(
                        "  \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'      \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"
                    )
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"
                        "\n")
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 1:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/audi1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/audi1.gif')
                                t.write(c1.loc[1,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 2:
                            try:
                                import turtle as t
                                t.penup()
                                s = t.Screen()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/audi2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/audi2.gif')
                                t.write(c1.loc[2,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 3:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/audi3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/audi3.gif')
                                t.write(c1.loc[3,:])
                                t.goto(-150,10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 4:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/audi4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/audi4.gif')
                                t.write(c1.loc[4, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 5:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(210, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/audi5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/audi5.gif')
                                t.write(c1.loc[5, :])
                                t.goto(-180, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print(
                                "\n"
                                "                                              UH-OH                                               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                                "\n"
                                "                                              UH-OH                                               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"
                                "\n")
            elif ch1.lower() == 'bajaj':
                t11 = fontstyle.apply(
                    "\n"
                    "                                     BAJAJ                   \n"
                    "      where innovation takes the lead and excellence races to the forefront!    \n"
                    "\n",'bold/underline/YELLOW_BG/black')
                print(t11)
                print('In Bajaj this was the most sold car in 2023.the specifications are given below')
                try:
                    import turtle as t
                    s = t.Screen()
                    t.penup()
                    t.goto(170, -120)
                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/Bajajf.gif')
                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/Bajajf.gif')
                    t.write(c1.loc[6, :])
                    t.goto(-150, 10)
                    t.mainloop()
                    t.done()
                except t.Terminator:
                    break
            elif ch1.upper() == 'BMW':
                t11 = fontstyle.apply(
                    "\n"
                    " Rev up your anticipation as we unveil the champions from BMW's lineup in 2023 \n" 
                    " where luxury meets performance,            \n"
                    " and innovation takes the driver's seat!     \n"
                    "\n",'bold/underline/GREEN_BG')
                print(t11)
                print()
                print(c1.loc[7:15,'car_name'])
                while True:
                    print(
                        "\n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'      \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "\n")
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        "\n"
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"
                        "\n")
                        name = int(input())
                        if name == 7:
                                try:
                                    import turtle as t
                                    s = t.Screen()
                                    t.penup()
                                    t.goto(170, -120)   
                                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw1.gif')                                
                                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw1.gif')
                                    t.write(c1.loc[7, :])
                                    t.goto(-150, 10)
                                    t.mainloop()
                                    t.done()
                                except t.Terminator:
                                    break
                        elif name == 8:
                                try:
                                    import turtle as t
                                    s = t.Screen()
                                    t.penup()
                                    t.goto(170, -120)
                                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw2.gif')
                                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw2.gif')
                                    t.write(c1.loc[8, :])
                                    t.goto(-150, 10)
                                    t.mainloop()
                                    t.done()
                                except t.Terminator:
                                    break
                        elif name == 9:
                                try:
                                    import turtle as t
                                    s = t.Screen()
                                    t.penup()
                                    t.goto(200, -120)
                                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw3.gif')
                                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw3.gif')
                                    t.write(c1.loc[9, :])
                                    t.goto(-170, 10)
                                    t.mainloop()
                                    t.done()
                                except t.Terminator:
                                    break
                        elif name == 10:                         
                                try:
                                    import turtle as t
                                    s = t.Screen()
                                    t.penup()
                                    t.goto(200, -120)    
                                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw4.gif')
                                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw4.gif')
                                    t.write(c1.loc[10, :])
                                    t.goto(-190, 10)
                                    t.mainloop()
                                    t.done()
                                except t.Terminator:
                                    break
                        elif name == 11:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(200, -120)                                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw5.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw5.gif')
                                t.write(c1.loc[11, :])
                                t.goto(-190, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 12:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw6.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw6.gif')
                                t.write(c1.loc[12, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 13:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw7.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw7.gif')
                                t.write(c1.loc[13, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break                        
                        elif name == 14:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)                            
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw8.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw8.gif')
                                t.write(c1.loc[14, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 15:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)                                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw9.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/bmw9.gif')
                                t.write(c1.loc[15, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print(                              
                                "\n"
                                "                                              UH-OH                                               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
            elif ch1.lower() == 'byd':
                t11 = fontstyle.apply(
                    "\n"
                    "                                      BYD                          \n" 
                    "                 where electric elegance and cutting-edge technology            \n" 
                    "                   pave the way for automotive excellence!                      \n"
                    "\n",'bold/BLUE_BG/black')
                print('In BYD this was the most sold car in 2023.the specifications are given below')
                print(t11)
                try:
                    import turtle as t
                    s = t.Screen()
                    t.penup()
                    t.goto(170, -120)            
                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/byd.gif')                
                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/byd.gif')
                    t.write(c1.loc[16, :])
                    t.goto(-150, 10)
                    t.mainloop()
                    t.done()
                except t.Terminator:
                    break
            elif ch1.lower() == 'datsun':
                t11 = fontstyle.apply(
                    "\n"
                    "                                     DATSUN                \n"
                    "                            Driving innovation with style,                      \n" 
                    "                                 affordability, and      \n" 
                    "                               reliable performance.                            \n"
                    "\n",'bold/underline/BLUE_BG/black')
                print(t11)
                print()
                print('The models of Datsun that were top in the year 2023 are')
                print(c1.loc[17:19,'car_name'])
                while True:
                    print(
                        "\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'      \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"
                        )
                    chh1=input()
                    if chh1 == 'a':
                        print(
                            "\n"
                            " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                            "               (please enter the number given beside) \n"
                            "\n")
                        name = int(input())
                        if name == 17:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)    
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/datsun1.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/datsun1.gif')
                                t.write(c1.loc[17, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 18:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(310, -120)                                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/datsun2.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/datsun2.gif')
                                t.write(c1.loc[18, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 19:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)                                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/datsun3.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/datsun3.gif')
                                t.write(c1.loc[19, :])
                                t.goto(-150, 10)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print()
                            print(                                
                                "\n"
                                "                                              UH-OH                                              \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(                                
                            "\n"
                            "                                              UH-OH                                               \n"
                            "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                            " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                            "\n")
            elif ch1.lower() == 'ferrari':
                t11 = fontstyle.apply(
                    "\n"
                    "                                     FERRARI               \n"
                    "                                 Iconic elegance,       \n" 
                    "                              relentless performance,                           \n"
                    "                           and the thrill of pure speed.                        \n"
                    "\n",'bold/underline/GREEN_BG')
                print(t11)
                print()
                print('''Unfortunately there are no showrooms for Ferrari in Bangalore ,so we have attatched the Mumbai showroom contact number''')
                print('-'*100)
                print(c1.loc[20:24,'car_name'])
                while True:
                    print("\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'      \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"                        
                        "\n")
                    chh1=input()
                    if chh1 == 'a':
                        print(                        
                            "\n"
                            " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"                        
                        "\n")
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 20:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)                                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari1.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari1.gif')
                                t.write(c1.loc[20,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 21:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)                                
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari2.gif')
                                t.write(c1.loc[21,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 22:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(300,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari3.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari3.gif')
                                t.write(c1.loc[22,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 23:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-100)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari4.gif')
                                t.write(c1.loc[23,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 24:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(300,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ferrari5.gif')
                                t.write(c1.loc[24,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print(
                                "\n"
                                "                                              UH-OH                                               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")
                    elif chh1 == 'b':
                        print('The journey concludes, steering you back to the starting ')
                        break
                    else:
                        print(                                
                            "\n"
                                "                                              UH-OH                                               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")          
            elif ch1.lower() == 'force':
                t11 = fontstyle.apply(
                    "\n"
                    "                                   FORCE CARS          \n"
                    "         Commanding the road with rugged strength and versatile performance.    \n"
                    "\n",'bold/underline/GREEN_BG/white')
                print(t11)
                print()
                print(c1.loc[25:26,'car_name'])
                print('In Force this was the most sold car in 2023.the specifications are given below')
                try:
                    import turtle as t
                    s = t.Screen()
                    t.penup()
                    t.goto(170, -110)
                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/force.gif')
                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/force.gif')
                    t.write(c1.loc[25, :], align='left')
                    t.goto(-150, 0)
                    t.mainloop()
                    t.done()
                except t.Terminator:
                    break
            elif ch1.lower() == 'honda':
                t11 = fontstyle.apply(
                    "\n"
                    "                                   HONDA CARS         \n"
                    "                      Elevating every journey with efficiency,                  \n"
                    "                                  reliability,              \n"
                    "                           and a touch of innovation.                           \n"
                    "\n",'bold/underline/BLUE_BG/black')
                print(t11)
                print()
                print(c1.loc[26:31,'car_name'])
                while True:
                    print(
                        "\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'     \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"
                        "\n")
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        "\n"
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"                        
                        "\n")
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 26:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/honda1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/honda1.gif')
                                t.write(c1.loc[26,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 27:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/honda2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/honda2.gif')
                                t.write(c1.loc[27,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 28:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/honda3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/honda3.gif')
                                t.write(c1.loc[28,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 29:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(200,-100)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/honda4.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/honda4.gif')
                                t.write(c1.loc[29,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 30:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/honda5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/honda5.gif')
                                t.write(c1.loc[30,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 31:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-100)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/honda6.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/honda6.gif')
                                t.write(c1.loc[31,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print()
                            print(
                                "\n"
                                "                                              UH-OH                                               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(                                
                            "\n"
                            "                                              UH-OH                                               \n"
                            "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                            " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                            "\n")
            elif ch1.lower() == 'hyundai':
                t11 = fontstyle.apply(
                    "\n"
                    "                                  HYUNDAI CARS         \n"
                    "                   Redefining mobility with cutting-edge design,                \n"
                    "                                   technology,            \n"
                    "                            and unmatched reliability.                          \n"
                    "\n",'bold/underline/GREEN_BG')
                print(t11)
                print()
                print(c1.loc[32:41,'car_name'])
                while True:
                    print(
                        "\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline? \n"
                        "     Cruise into the details – type 'a'      \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"
                        )
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"                        
                        )
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 32:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(200,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai1.gif')
                                t.write(c1.loc[32,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 33:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai2.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai2.gif')
                                t.write(c1.loc[33,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 34:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(370,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai3.gif')
                                t.write(c1.loc[34,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 35:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai4.gif')
                                t.write(c1.loc[35,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 36:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(170,-120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai5.gif')
                                t.write(c1.loc[36,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 37:
                            try:
                                import turtle as t
                                s=t.Screen()
                                t.penup()
                                t.goto(270,-80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai6.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai6.gif')
                                t.write(c1.loc[37,:], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 38:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(370, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai7.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai7.gif')
                                t.write(c1.loc[38, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 39:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai8.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai8.gif')
                                t.write(c1.loc[39, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 40:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai9.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai9.gif')
                                t.write(c1.loc[40, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 41:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai10.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/hyundai10.gif')
                                t.write(c1.loc[41, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        else:
                            print()
                            print(                                
                                "                 UH-OH\n"
                                "       🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                " Please recheck your route and provide a valid input.\n"                            
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                            "\n"
                            "                 UH-OH\n"
                            "       🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            " Please recheck your route and provide a valid input.\n"
                            "\n"
                        )
            elif ch1.lower() == 'jaguar':
                t11 = fontstyle.apply(
                    "\n"
                    "                 JAGUAR CARS\n"
                    " Effortless elegance meets exhilarating performance on the prowl.\n"
                    "\n",
                    'bold/underline/GREEN_BG/darkcyan'
                )
                print(t11)
                print()
                print(c1.loc[42, 'car_name'])
                print('In Jaguar this was the most sold model in 2023. The specifications are given below')
                try:
                    import turtle as t
                    s = t.Screen()
                    t.penup()
                    t.goto(170, -80)
                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/jaguar1.gif')
                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/jaguar1.gif')
                    t.write(c1.loc[42, :], align='left')
                    t.goto(-150, 0)
                    t.mainloop()
                except t.Terminator:
                    break
            elif ch1.lower() == 'jeep':
                t11 = fontstyle.apply(                    
                    "                    JEEP\n"
                    "       Unleash adventure with rugged capability\n"
                    "       and iconic off-road heritage.\n",
                    'bold/underline/CYAN_BG'
                )
                print(t11)
                print()
                print(c1.loc[43:45, 'car_name'])
                while True:
                    print(                        
                        "    Ready to kick the tires and feel the adrenaline?\n"
                        "     Cruise into the details – type 'a'\n"
                        "     for specs - type 'b' to keep the mystery alive!\n"                     
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(                            
                            " Select your dream ride for an up-close encounter 🔎\n"
                            "       (Please enter the number given beside)\n"                         
                        )
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 43:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(500, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/jeep1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/jeep1.gif')
                                t.write(c1.loc[43, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 44:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/jeep2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/jeep2.gif')
                                t.write(c1.loc[44, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 45:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(240, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/jeep3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/jeep3.gif')
                                t.write(c1.loc[45, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        else:
                            print()
                            print(
                                "                 UH-OH\n"
                                "       🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                " Please recheck your route and provide a valid input.\n"
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                            "                 UH-OH\n"
                            "       🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            " Please recheck your route and provide a valid input.\n"
                        )
            elif ch1.lower() == 'kia':
                t11 = fontstyle.apply(
                    "                  KIA CARS\n"
                    "        Inspiring journeys with sleek design,\n"
                    "        advanced technology,\n"
                    "        and unbeatable value.\n"
                    "\n",
                    'bold/underline/YELLOW_BG/red'
                )
                print(t11)
                print()
                print(c1.loc[46:48, 'car_name'])
                while True:
                    print(
                        "    Ready to kick the tires and feel the adrenaline?\n"
                        "     Cruise into the details – type 'a'\n"
                        "     for specs - type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(
                            "\n"
                            " Select your dream ride for an up-close encounter 🔎🔎\n"
                            "       (Please enter the number given beside)\n"
                            "\n"
                        )
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 46:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/kia1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/kia1.gif')
                                t.write(c1.loc[46, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 47:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/kia2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/kia2.gif')
                                t.write(c1.loc[47, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 48:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(470, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/kia3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/kia3.gif')
                                t.write(c1.loc[48, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print()
                            print(
                                "\n"
                                "                 UH-OH\n"
                                "       🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                " Please recheck your route and provide a valid input.\n"
                                "\n"
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    
                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            "Please recheck your route and provide a valid input "
                            "to stay on the smooth highway of interaction.\n"
                        )

            elif ch1.lower() == 'lamborghini':
                t11 = fontstyle.apply(
                    "LAMBORGHINI\n"
                    "Where cutting-edge design meets raw,\n"
                    "unbridled power.\n",
                    'bold/underline/BLUE_BG/black'
                )
                print(t11)
                print()
                print(c1.loc[49, 'car_name'])
                print(
                    'In Lamborghini, this was the most sold model in '
                    '2023. The specifications are given below.'
                )
                try:
                    import turtle as t
                    s = t.Screen()
                    t.penup()
                    t.goto(170, -120)
                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/lam.gif')
                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/lam.gif')
                    t.write(c1.loc[49, :], align='left')
                    t.goto(-150, 0)
                    t.mainloop()
                except t.Terminator:
                    break
            elif ch1.lower() == 'land rover':
                t11 = fontstyle.apply(
                    "LAND ROVER\n"
                    "Elevating exploration with luxury,\n"
                    "capability, and iconic British craftsmanship.\n",
                    'bold/underline/WHITE_BG/b'
                )
                print(t11)
                print()
                print(c1.loc[50:53, 'car_name'])
                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details:\n"
                        "Type 'a' for specifications.\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close "
                            "and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )
                        name = int(input())
                        if name == 50:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(520, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/land1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/land1.gif')
                                t.write(c1.loc[50, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 51:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(230, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/land2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/land2.gif')
                                t.write(c1.loc[51, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 52:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/land3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/land3.gif')
                                t.write(c1.loc[52, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 53:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/land4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/land4.gif')
                                t.write(c1.loc[53, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        else:
                            print()
                            print(
                                "UH-OH\n"
                                "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                "Please recheck your route and provide a valid input "
                                "to stay on the smooth highway of interaction.\n"
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            "Please recheck your route and provide a valid input "
                            "to stay on the smooth highway of interaction.\n"
                        )
            elif ch1.lower() == 'lexus':
                t11 = fontstyle.apply(
                    "LEXUS CARS\n"
                    "Meticulous craftsmanship,\n"
                    "unparalleled comfort,\n"
                    "and a pursuit of perfection in every drive.\n",
                    'bold/underline/YELLOW_BG/black'
                )
                print(t11)
                print()
                print(c1.loc[54:55, 'car_name'])
                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details:\n"
                        "Type 'a' for specifications.\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close "
                            "and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 54:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/lexus1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/lexus1.gif')
                                t.write(c1.loc[54, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 55:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/lexus2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/lexus2.gif')
                                t.write(c1.loc[55, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        else:
                            print()
                            print(
                                "UH-OH\n"
                                "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                "Please recheck your route and provide a valid input "
                                "to stay on the smooth highway of interaction.\n"
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            "Please recheck your route and provide a valid input "
                            "to stay on the smooth highway of interaction.\n"
                        )
            elif ch1.lower() == 'mahindra':
                t11 = fontstyle.apply(
                    "MAHINDRA CARS\n"
                    "Rugged reliability,\n"
                    "unmatched performance,\n"
                    "and driving innovation for the bold explorers.\n",
                    'bold/underline/CYAN_BG'
                )
                print(t11)
                print()
                print(c1.loc[56:67, 'car_name'])
                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details:\n"
                        "Type 'a' for specifications.\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close "
                            "and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )
                        name = int(input())
                        print()
                        print(
                            "IGNITE EXCITEMENT, BEHOLD THE UNVEILING "
                            "OF AUTOMOTIVE PERFECTION."
                        )
                        if name == 56:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi1.gif')

                                t.write(c1.loc[56, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 57:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi2.gif')
                                t.write(c1.loc[57, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 58:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi3.gif')
                                t.write(c1.loc[58, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 59:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi4.gif')
                                t.write(c1.loc[59, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 60:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi5.gif')
                                t.write(c1.loc[60, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 61:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi6.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi6.gif')
                                t.write(c1.loc[61, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 62:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi7.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi7.gif')
                                t.write(c1.loc[62, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 63:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(230, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi8.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi8.gif')
                                t.write(c1.loc[63, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 64:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(200, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi9.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi9.gif')
                                t.write(c1.loc[64, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 65:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi10.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi10.gif')
                                t.write(c1.loc[65, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 66:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(250, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi11.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi11.gif')
                                t.write(c1.loc[66, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 67:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi12.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mahi12.gif')
                                t.write(c1.loc[67, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth "
                                "highway of interaction.\n"
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth "
                            "highway of interaction.\n"
                        )
            elif ch1.lower() == 'maruti':
                t11 = fontstyle.apply(
                    "MARUTI CARS\n"
                    "Driving dreams with practicality,\n"
                    "fuel efficiency,\n"
                    "and trust on every road.\n",
                    'bold/underline/YELLOW_BG/red'
                )
                print(t11)
                print()
                print(c1.loc[68:83, 'car_name'])
                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details:\n"
                        "Type 'a' for specifications.\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close "
                            "and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )
                        name = int(input())
                        print()
                        print(
                            "IGNITE EXCITEMENT, BEHOLD THE UNVEILING "
                            "OF AUTOMOTIVE PERFECTION."
                        )
                        if name == 68:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti1.gif')
                                t.write(c1.loc[68, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 69:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -100)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti2.gif')

                                t.write(c1.loc[69, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 70:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -110)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti3.gif')

                                t.write(c1.loc[70, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 71:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti4.gif')

                                t.write(c1.loc[71, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 72:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti5.gif')

                                t.write(c1.loc[72, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 73:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti6.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti6.gif')

                                t.write(c1.loc[73, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 74:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(530, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti7.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti7.gif')

                                t.write(c1.loc[74, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 75:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti8.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti8.gif')

                                t.write(c1.loc[75, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 76:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti9.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti9.gif')

                                t.write(c1.loc[76, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 77:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti10.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti10.gif')

                                t.write(c1.loc[77, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 78:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -130)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti11.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti11.gif')

                                t.write(c1.loc[78, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 79:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti12.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti12.gif')

                                t.write(c1.loc[79, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 80:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti13.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti13.gif')

                                t.write(c1.loc[80, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 81:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti14.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti14.gif')

                                t.write(c1.loc[81, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 82:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti15.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti15.gif')

                                t.write(c1.loc[82, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 83:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti16.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/maruti16.gif')

                                t.write(c1.loc[83, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth "
                                "highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth "
                            "highway of interaction.\n"
                        )

            elif ch1.lower() == 'maserati':
                t11 = fontstyle.apply(
                    "MASERATI\n"
                    "A symphony of luxury and performance,\n"
                    "where Italian craftsmanship meets exhilarating speed.\n",
                    'bold/underline/GREEN_BG/black'
                )

                print(t11)
                print()
                print(
                    'In Maserati, this was the most sold model in 2023. '
                    'The specifications are given below.'
                )

                try:
                    import turtle as t
                    s = t.Screen()
                    t.penup()
                    t.goto(170, -120)

                    s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/masera.gif')
                    t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/masera.gif')

                    t.write(c1.loc[84, :], align='left')
                    t.goto(-150, 0)
                    t.mainloop()

                except t.Terminator:
                    break

            elif ch1.lower() == 'mercedes benz':

                t11 = fontstyle.apply(
                    "MERCEDES-BENZ\n"
                    "Pioneering luxury and innovation,\n"
                    "redefining the art of driving.\n",
                    'bold/underline/CYAN_BG/black'
                )

                print(t11)
                print()
                print(c1.loc[85:96, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details:\n"
                        "Type 'a' for specifications.\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and "
                            "personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print(
                            "IGNITE EXCITEMENT, BEHOLD THE UNVEILING "
                            "OF AUTOMOTIVE PERFECTION."
                        )

                        if name == 85:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz1.gif')

                                t.write(c1.loc[85, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 86:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(230, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz2.gif')

                                t.write(c1.loc[86, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 87:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz3.gif')

                                t.write(c1.loc[87, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 88:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(230, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz4.gif')

                                t.write(c1.loc[88, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 89:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(250, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz5.gif')
                                t.write(c1.loc[89, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break

                        elif name == 90:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz6.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz6.gif')

                                t.write(c1.loc[90, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 91:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz7.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz7.gif')

                                t.write(c1.loc[91, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 92:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(250, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz8.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz8.gif')

                                t.write(c1.loc[92, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 93:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(210, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz9.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz9.gif')

                                t.write(c1.loc[93, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 94:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(250, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz10.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz10.gif')

                                t.write(c1.loc[94, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 95:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(300, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz11.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz11.gif')

                                t.write(c1.loc[95, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 96:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(300, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/merz11.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/merz11.gif')

                                t.write(c1.loc[96, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth "
                                "highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨 Looks like we hit a detour! 🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth "
                            "highway of interaction.\n"
                        )

            elif ch1.lower() == 'mg motor':
                t11 = fontstyle.apply(
                    "MG MOTORS\n"
                    "Elevating the drive with modern style,\n"
                    "cutting-edge technology,\n"
                    "and British heritage.\n",
                    'bold/underline/GREEN_BG/red'
                )

                print(t11)
                print()
                print(c1.loc[97:101, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details:\n"
                        "Type 'a' for specifications.\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close "
                            "and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print(
                            "IGNITE EXCITEMENT, BEHOLD THE UNVEILING "
                            "OF AUTOMOTIVE PERFECTION."
                        )

                        if name == 97:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(200, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mg1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mg1.gif')

                                t.write(c1.loc[97, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 98:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mg2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mg2.gif')

                                t.write(c1.loc[98, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 99:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mg3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mg3.gif')

                                t.write(c1.loc[99, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 100:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mg4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mg4.gif')

                                t.write(c1.loc[100, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break
                        elif name == 101:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mg5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mg5.gif')

                                t.write(c1.loc[101, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )

            elif ch1.lower() == 'mini':
                t11 = fontstyle.apply(
                    "MINI COOPER\n"
                    "A compact revolution of iconic design,\n"
                    "spirited driving,\n"
                    "and endless personalization.\n",
                    'bold/underline/YELLOW_BG/black'
                )

                print(t11)
                print()
                print(c1.loc[102:104, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 102:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mini1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mini1.gif')

                                t.write(c1.loc[102, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 103:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mini2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mini2.gif')

                                t.write(c1.loc[103, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 104:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/mini3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/mini3.gif')

                                t.write(c1.loc[104, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )
            elif ch1.lower() == 'nissan':
                t11 = fontstyle.apply(
                    "NISSAN\n"
                    "Innovating the future of mobility with sleek design,\n"
                    "advanced technology,\n"
                    "and dynamic performance.\n",
                    'bold/underline/YELLOW_BG/purple'
                )

                print(t11)
                print()
                print(c1.loc[105:107, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 105:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/nis1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/nis1.gif')

                                t.write(c1.loc[105, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 106:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/nis2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/nis2.gif')

                                t.write(c1.loc[106, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 107:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/nis3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/nis3.gif')

                                t.write(c1.loc[107, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )

            elif ch1.lower() == 'porsche':
                t11 = fontstyle.apply(
                    "PORSCHE\n"
                    "Unleashing precision,\n"
                    "passion,\n"
                    "and timeless performance on every curve.\n",
                    'bold/underline/BLUE_BG/black'
                )

                print(t11)
                print()
                print(c1.loc[108:109, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 108:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/p1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/p1.gif')

                                t.write(c1.loc[108, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 109:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/p2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/p2.gif')

                                t.write(c1.loc[109, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )

            elif ch1.lower() == 'renault':
                t11 = fontstyle.apply(
                    "RENAULT CARS\n"
                    "Embrace the drive with French flair,\n"
                    "innovation,\n"
                    "and efficient elegance.\n",
                    'bold/underline/GREEN_BG/darkcyan'
                )

                print(t11)
                print()
                print(c1.loc[110:112, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 110:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(400, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ren1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ren1.gif')

                                t.write(c1.loc[110, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 111:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ren2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ren2.gif')

                                t.write(c1.loc[111, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 112:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/ren3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/ren3.gif')

                                t.write(c1.loc[112, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )

            elif ch1.lower() == 'rolls royce':
                t11 = fontstyle.apply(
                    "ROLLS-ROYCE\n"
                    "Where opulence meets perfection,\n"
                    "defining the epitome of luxury in automotive craftsmanship.\n",
                    'bold/underline/YELLOW_BG/black'
                )

                print(t11)
                print()
                print(c1.loc[113:114, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 113:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/rolls1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/rolls1.gif')

                                t.write(c1.loc[113, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 114:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/rolls2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/rolls2.gif')

                                t.write(c1.loc[114, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )
            elif ch1.lower() == 'skoda':
                t11 = fontstyle.apply(
                    "ŠKODA CARS\n"
                    "Elevating everyday journeys with Czech precision,\n"
                    "smart design,\n"
                    "and reliable performance.\n",
                    'bold/underline/CYAN_BG/purple'
                )
                print(t11)
                print()
                print(c1.loc[115:119, 'car_name'])
                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )
                    chh1 = input()
                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 115:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(240, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/sk1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/sk1.gif')
                                t.write(c1.loc[115, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 116:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/sk2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/sk2.gif')
                                t.write(c1.loc[116, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 117:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/sk3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/sk3.gif')
                                t.write(c1.loc[117, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                            except t.Terminator:
                                break
                        elif name == 118:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/sk4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/sk4.gif')

                                t.write(c1.loc[118, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 119:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(300, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/sk5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/sk5.gif')

                                t.write(c1.loc[119, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )

            elif ch1.lower() == 'tata':
                t11 = fontstyle.apply(
                    "TATA CARS\n"
                    "Driving aspirations with innovation,\n"
                    "affordability,\n"
                    "and a commitment to a sustainable future.\n",
                    'bold/underline/GREEN_BG/black'
                )

                print(t11)
                print()
                print(c1.loc[120:126, 'car_name'])

                while True:
                    print(
                        "Ready to kick the tires and feel the adrenaline?\n"
                        "Cruise into the details: type 'a' for specs\n"
                        "Type 'b' to keep the mystery alive!\n"
                    )

                    chh1 = input()

                    if chh1 == 'a':
                        print(
                            "Select your dream ride for an up-close and personal encounter 🔎🔎\n"
                            "(Please enter the number given beside)\n"
                        )

                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 120:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata1.gif')

                                t.write(c1.loc[120, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 121:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(300, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata2.gif')

                                t.write(c1.loc[121, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 122:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(300, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata3.gif')

                                t.write(c1.loc[122, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 123:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata4.gif')

                                t.write(c1.loc[123, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 124:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata5.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata5.gif')

                                t.write(c1.loc[124, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 125:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata6.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata6.gif')

                                t.write(c1.loc[125, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        elif name == 126:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)

                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/tata7.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/tata7.gif')

                                t.write(c1.loc[126, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()

                            except t.Terminator:
                                break

                        else:
                            print(
                                "UH-OH\n"
                                "🚨🚨Looks like we hit a detour!🚨🚨\n"
                                "Please recheck your route and provide "
                                "a valid input to stay on the smooth highway of interaction.\n"
                            )

                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break

                    else:
                        print(
                            "UH-OH\n"
                            "🚨🚨Looks like we hit a detour!🚨🚨\n"
                            "Please recheck your route and provide "
                            "a valid input to stay on the smooth highway of interaction.\n"
                        )
                print(t11)
                print()
                print(c1.loc[127:130,'car_name'])
                while True:
                    print(
                        "\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'                   \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"                        
                        "\n")
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        "\n"
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"
                        "\n")
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 127:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/toy1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/toy1.gif')
                                t.write(c1.loc[127, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 128:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/toy2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/toy2.gif')
                                t.write(c1.loc[128, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 129:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/toy3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/toy3.gif')
                                t.write(c1.loc[129, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 130:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/toy4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/toy4.gif')
                                t.write(c1.loc[130, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print(
                                "\n"
                                "                                              UH-OH                 \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                                "\n"
                                "                                              UH-OH               \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")
            elif ch1.lower() =='volkswagon':
                t11 = fontstyle.apply(
                    "\n"
                    "                                VOLKSWAGEN CARS                         \n"
                    "                  Driving excellence through German engineering,                \n"
                    "                                  innovation,               \n"
                    "                              and timeless design.  \n"
                    "\n",'bold/underline/green/BLUE_BG')
                print(t11)
                print()
                print(c1.loc[131:134,'car_name'])
                while True:
                    print(
                        "\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'                  \n"
                        "     for specs - type 'b' to keep themystery alive!:     \n"
                        "                                                          \n"
                        "\n")
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        "\n"
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"                        
                        "\n")
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")
                        if name == 131:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(230, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volks1.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volks1.gif')
                                t.write(c1.loc[131, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 132:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volks2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volks2.gif')
                                t.write(c1.loc[132, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 133:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -120)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volks3.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volks3.gif')
                                t.write(c1.loc[133, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 134:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(300, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volks4.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volks4.gif')
                                t.write(c1.loc[134, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print(                               
                                "\n"
                                "                                              UH-OH              \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                            
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(                               
                            "\n"
                                "                                              UH-OH              \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"
                                "\n")
            elif ch1.lower() == 'volvo':
                t11 = fontstyle.apply("\n"
                                      "                                   VOLVO CARS        \n"
                                      "                                    Safety,                   \n"
                                      "                             Scandinavian elegance,                             \n"
                                      "                           and sustainable innovation,                          \n"
                                      "                     redefining the modern driving experience.                  \n"
                                      "\n",'bold/underline/GREEN_BG')
                print(t11)
                print()
                print(c1.loc[135:,'car_name'])
                while True:
                    print(
                        "\n"
                        "                                                          \n"
                        "    Ready to kick the tires and feel the adrenaline?      \n"
                        "     Cruise into the details – type 'a'                   \n"
                        "     for specs - type 'b' to keep the mystery alive!:     \n"
                        "                                                          \n"
                        "\n")
                    chh1=input()
                    if chh1 == 'a':
                        print(
                        "\n"
                        " Select your dream ride for an up-close and personal encounter🔎🔎\n"
                        "               (please enter the number given beside)              \n"                        
                        "\n")
                        name = int(input())
                        print()
                        print("IGNITE EXCITEMENT, BEHOLD THE UNVEILING OF AUTOMOTIVE PERFECTION.")

                        if name == 135:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(170, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volvo1.gif')                                
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volvo1.gif')
                                t.write(c1.loc[135, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 136:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(320, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volvo2.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volvo2.gif')
                                t.write(c1.loc[136, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        elif name == 137:
                            try:
                                import turtle as t
                                s = t.Screen()
                                t.penup()
                                t.goto(320, -80)
                                s.addshape('C:/Users/mohit/OneDrive/Desktop/CARS/volvo3.gif')
                                t.shape('C:/Users/mohit/OneDrive/Desktop/CARS/volvo3.gif')
                                t.write(c1.loc[137, :], align='left')
                                t.goto(-150, 0)
                                t.mainloop()
                                t.done()
                            except t.Terminator:
                                break
                        else:
                            print(
                                "\n"
                                "                                              UH-OH             \n"
                                " 🚨🚨Looks like we hit a detour!🚨🚨 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"                                
                                "\n")
                    elif chh1 == 'b':
                        print()
                        print('The journey concludes, steering you back to the starting point')
                        break
                    else:
                        print(
                                "\n"
                                "                                              UH-OH              \n"
                                "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
                                " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n"
                                "\n")
#GRAPH CODE
    elif ch == 'b':
        while True:
            print("\n"
                  "\n"
                  "       🌟 Welcome to Data Insights Central! 📊     \n"
                  "          Ready to dive into the numbers?           \n"
                  "    Select a statistic that sparks your curiosity:  \n"
                  "             a. The Type of Fuel Used               \n"
                  "             b. The Count of Cylinders              \n"
                  "             c. The Capacity of Seats               \n"
                  "             d. Type of Transmission                \n"
                  "             e. Capacity of the Fuel Tank           \n"
                  "             f. Type of Body                        \n"
                  "             g. Ratings                             \n"
                  "\n"
                  )
            opt = input("Reply with the letter, or type 'exit' if you're ready to step out.")            
            if opt == 'a':
                fuel = df['fuel'].value_counts()
                plt.figure(figsize=(12,12))
                plt.pie(fuel, labels=fuel.index ,autopct='%1.1f%%',colors=sns.color_palette('deep'))
                plt.title('The Type of Fuel Used', fontsize=20,color='purple')
                plt.show()
                print("\n"
                      "\n"
                      "                                             Hello there!                 \n"
                      "                                     Ready for more excitement?                                  \n"
                      " If you're up for it, type 'yes' to continue the journey. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!        \n"                    
                      "\n")
                opt2 = input()
                if opt2 == 'yes':
                    pass
                elif opt2 == 'exit':
                    print("\n"
                          "\n"
                          "                          Exiting Data Insights Central!                          \n"
                          "                             Thanks for stopping by.         \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!            \n"
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'b':
                lab = ['4 cylinders','3 cylinders','6 cylinders','8 cylinders','0 cylinders','12 cylinders','1 cylinders','5 cylinders']
                cyl = df['no_cylinder'].value_counts()
                plt.figure(figsize=(12,12))
                plt.pie(x=cyl, labels=lab,autopct='%1.1f%%',colors=sns.color_palette('muted'))
                plt.title('The Count of Cylinders', fontsize=20,color='purple')
                plt.show()
                print("\n"
                      "\n"
                      "                                             Hello there!                 \n"
                      "                                     Ready for more excitement?                                  \n"
                      " If you're up for it, type 'yes' to continue the journey. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!         \n"                      
                      "\n")
                opt3 = input()
                if opt3 == 'yes':
                    pass
                elif opt3 == 'exit':
                    print("\n"
                          "\n"
                          "                          Exiting Data Insights Central!                          \n"
                          "                             Thanks for stopping by.          \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!             \n"                          
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'c':
                lab = ['5 seater','7 seater ', '4 seater', '2 seater', '6 seater ','8 seater']
                seat = df['seating_capacity'].value_counts()
                plt.figure(figsize=(12,12))
                plt.pie(x=seat, labels=lab ,autopct='%1.1f%%',colors=sns.color_palette('dark'))
                plt.title('The Capacity of Seats', fontsize=20,color='purple')
                plt.show()
                print("\n"                     
                      "\n"
                      "                                             Hello there!                   \n"
                      "                                     Ready for more excitement?                                  \n"
                      " If you're up for it, type 'yes' to continue the journey. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!         \n"
                      "\n")
                opt4 = input()
                if opt4 == 'yes':
                    pass
                elif opt4 == 'exit':
                    print("\n"
                          "\n"
                          "                          Exiting Data Insights Central!   \n"
                          "                             Thanks for stopping by.         \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!            \n"
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'd':
                trans = df['transmission_type'].value_counts()
                plt.figure(figsize=(12,12))
                plt.pie(trans, labels=trans.index ,autopct='%1.1f%%',colors=sns.color_palette('bright'))
                plt.title('Type of Transmission', fontsize=20,color='purple')
                plt.show()
                print("\n"                     
                      "\n"
                      "                                             Hello there!                   \n"
                      "                                     Ready for moreexcitement?                                  \n"
                      " If you're up for it, type 'yes' to continue thejourney. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!         \n"                    
                      "\n")
                opt5 = input()
                if opt5 == 'yes':
                    pass
                elif opt5 == 'exit':
                    print("\n"                          
                          "\n"
                          "                          Exiting Data Insights Central!                          \n"
                          "                             Thanks for stopping by.         \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!            \n"                          
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'e':
                ft =df.groupby('Company').size().reset_index(name='fuel_tank_capacity')
                plt.figure(figsize=(12, 12))
                plt.bar(ft['Company'], ft['fuel_tank_capacity'],color=sns.color_palette('colorblind'), label='fuel capacity inlts')
                plt.ylabel('Fuel Tank Capacity', fontsize=15,color='blue')
                plt.xlabel('Company', fontsize=15, color='red')
                plt.title('Capacity of the Fuel Tank', fontsize=20,color='purple')
                plt.xticks(rotation=45)
                plt.legend()
                plt.show()
                print("\n"                      
                      "\n"
                      "                                             Hello there!                   \n"
                      "                                     Ready for more excitement?                                  \n"
                      " If you're up for it, type 'yes' to continue the journey. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!           \n"
                      "\n")
                opt6 = input()
                if opt6 == 'yes':
                    pass
                elif opt6 == 'exit':
                    print("\n"
                          "\n"
                          "                          Exiting Data Insights Central!    \n"
                          "                             Thanks for stopping by.          \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!             \n"                          
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'f':
                body = df['body_type'].value_counts()
                plt.figure(figsize=(12,12))
                plt.pie(body, labels=body.index ,autopct='%1.1f%%',colors=sns.color_palette('pastel'))
                plt.title('Type of Body', fontsize=20,color='purple')
                plt.show()
                print("\n"
                      "\n"
                      "                                             Hello there!                 \n"
                      "                                     Ready for more excitement?                                  \n"
                      " If you're up for it, type 'yes' to continue the journey. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!        \n"                      
                      "\n")
                opt7 = input()
                if opt7 == 'yes':
                    pass
                elif opt7 == 'exit':
                    print("\n"
                          "\n"
                          "                          Exiting Data Insights Central!                          \n"
                          "                             Thanks for stopping by.      \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!          \n"                    
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'g':
                rate = df.groupby('Company').size().reset_index(name='rating')
                plt.figure(figsize=(8,8))
                plt.bar(rate['Company'], rate['rating'], color=sns.color_palette('bright'), label='Ratings')
                plt.ylabel('Ratings', fontsize=15, color='blue')
                plt.xlabel('Company', fontsize=15, color='red')
                plt.title('Ratings', fontsize=20, color='purple')
                plt.xticks(rotation=50)
                plt.show()
                print("\n"
                      "\n"
                      "                                             Hello there!                    \n"
                      "                                     Ready for more excitement?                                  \n"
                      " If you're up for it, type 'yes' to continue the journey. If not, totally cool! Just type 'exit.'\n"
                      "                                          Nice meeting you!            \n"
                      "\n")
                opt8 = input()
                if opt8 == 'yes':
                    pass
                elif opt8 == 'exit':
                    print("\n"
                          "\n"
                          "                          Exiting Data Insights Central!                          \n"
                          "                             Thanks for stopping by.         \n"
                          "If you ever want to explore the world of stats again, we're just an option away.  \n"
                          "                              Have a fantastic day!            \n"
                          "\n")
                    break
                else:
                    print('INVALID INPUT!!!!')
            elif opt == 'exit':
                print("\n"
                      "\n"
                      "                          Exiting Data Insights Central!       \n"
                      "                             Thanks for stopping by.             \n"
                      "If you ever want to explore the world of stats again, we're just an option away.  \n"
                      "                              Have a fantastic day!                \n"
                      "\n")
                break
            else:
                print('INVALID!!!!')
    elif ch == 'c':
        print()
        print("\n"
              "            Exiting the virtual garage, your journey concludes !!!!        \n"
              "  Fueling gratitude for choosing our lanes – thank you for riding with us! \n"
              "\n")
        break
    else:
        print("\n"
              "                                              UH-OH                                 \n"
              "                             🚨🚨Looks like we hit a detour!🚨🚨                                 \n"
              " Please recheck your route and provide a valid input to stay on the smooth highway of interaction.\n")