
import turtle as t
from thing import screen
print("toolbar.py正在加载")

t.ht()
t.up()


class Toolbar(t.Turtle):
    def __init__(self) -> None:
        super().__init__()
        self.ht()
        self.up()
        self.toolbar = False
        self.toolbar_tai = 0
        print("工具栏创建完成")
    
    def build_toolbar(self) -> None:
        print("工具栏开始绘制")
        screen.tracer(0)
        self.clear()
        self.color("black")
        self.pensize(5)
        self.seth(0)
        """画出帮助栏"""
        self.up()
        self.goto(screen.window_width() / 2, screen.window_height() / 2-50)
        self.down()
        self.goto(-screen.window_width() / 2, screen.window_height() / 2-50)

        """画出选择栏"""
        self.fd(80)
        self.right(90)
        self.fd(screen.window_height())
        
        """画出工具栏"""
        if self.toolbar is True:
            self.up()
            self.seth(0)
            self.goto(-screen.window_width() / 2+110, screen.window_height() / 2-50)
            self.down()
            self.fd(300)
            self.right(90)
            self.fd(screen.window_height())
            self.right(90)
            self.fd(400)
            self.up()
            self.seth(0)
            self.goto(-screen.window_width() / 2+83, screen.window_height() / 2-154)
            self.down()
            self.fd(327)
        self.up()
        screen.update()
        print(f"工具栏绘制完成,目前状态：{self.toolbar}")

toolbar = Toolbar()
toolbar.build_toolbar()
print("toolbar.py加载完成")


r"""                                               @@             @@      @@                       ##
            ooOoo                                 @@       @@@@@@@@@@@@@@@@@@@@@@@@@                ##
          o8888888o                              @@               @@       @@     @@        ##################     ##############
          88" . "88                             @@ @@             @@       @@     @@                       ##      ##          ##
          (| -_- |)                            @@  @@             @@       @@     @@                     ##        ##          ##
          O\  =  /O                           @@   @@             @@       @@     @@                   ##          ##############
       ____/`---'\____                       @@    @@      @@@@@@@@@@@@@@@@@@@@@@@@@                 ##            ##          ##
     .'  \\|     |//  `.                           @@      @@     @@       @@                      ######          ##          ##
    /  \\|||  :  |||//  \                          @@      @@     @@       @@                    ##  ##  ##        ##          ##
   /  _||||| -:- |||||-  \                         @@      @@    @@        @@                  ##    ##    ##      ##          ##
   |   | \\\  -  /// |   |                         @@      @@@@@@@@@@@@@@@@@@@@@@@@@         ##      ##      ##    ##############
   | \_|  ''\---/''  |_/ |                         @@           @@        @@      @@       ##        ##            ##          ##
   \  .-\__  `-`  ___/-. /                         @@          @@         @@      @@     ##          ##            ##          ##
  ___`. .'  /--.--\  `. . __                       @@         @@          @@   @@ @@                 ##            ##          ##
 _____'. .'/-- . --\ '. . ___                      @@        @@           @@    @@@@                 ##            ##          ##
_____'. .'/--  . -- \ '. . ____                    @@       @@            @@      @@                 ##       ###########################
."""
 