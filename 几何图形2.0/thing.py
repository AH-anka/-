
print("thing.py正在加载")

import sys
import turtle as t
import os

def get_resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

lu_jing = os.path.dirname(os.path.abspath(__file__))

# 物体的坐标和长宽x, y, side_x, side_y
xy_biao:list[list[float, float, int, int] | bool | None] = [] # 物体的坐标和长宽x, y, side_x, side_y
name_id:list[str] = [] # 物体的唯一id
thing_id:list = [] # 物体的唯一id(self)可进行操作
t.ht()
t.up()
screen = t.Screen()
screen.setup(width=1.0, height=1.0)
screen.bgcolor("white")
screen.title("几何图形")


"""Camera是一个类,用于创建游戏中的相机, 可以设置相机位置，且只有一个相机"""
class Camera:
    """
    Camera是一个类,用于创建游戏中的相机, 可以设置相机位置
    camera_x, camera_y: 相机的位置
    """
    def __init__(self, camera_x:int, camera_y:int) -> None:
        self.camera_x = camera_x
        self.camera_y = camera_y
        print("相机创建完成")  

    @staticmethod
    def flush_thinhg() ->None:
        """刷新所有物体的坐标"""
        screen.tracer(0)  # 禁用自动更新
        for i in range(len(thing_id)):
            if thing_id[i] is not None:
                thing_id[i].flush_xy_no_update()
        screen.update()  # 一次性更新所有物体
        print("所有物体刷新完成")

    def move_camera(self, x:float, y:float) -> None:
        """移动相机
        x, y: 相机移动的距离, 单位为单位为像素
        """
        self.camera_x += x
        self.camera_y += y
        Camera.flush_thinhg()
        print(f"相机移动完成，距离：{x, y}")
    
    def set_camera_position(self, x:int, y:int) -> None:
        """设置相机位置
        x, y: 相机的位置, 单位为单位为像素
        """
        self.camera_x = x
        self.camera_y = y
        Camera.flush_thinhg()
        print(f"相机设置完成，位置：{x, y}")


camera = Camera(0, 0) # 唯一的相机


"""Thing是一个类,用于创建游戏中的物体,名字id具唯一性不可重复"""
class Thing(t.Turtle):
    """
    name: 物体的名字, 不可重复, 若为None则自动命名为thing1, thing2, ...
    x, y: 物体的坐标
    side_x, side_y: 物体的碰撞箱长宽
    lu_jing: 物体的图片路径, 若为None则无图片(隐藏)
    """
    def __init__(self, name: str | None, x: float, y: float, side_x: int, side_y: int, lu_jing: str | None) -> None:
        super().__init__()
        
        """建立唯一id"""
        if name is not None:
            if name not in name_id:
                name_id.append(name)
            else:
                name_id.append(Thing.ding_ying_ming_zi())
        else:
            name_id.append(Thing.ding_ying_ming_zi())
        """建立xy坐标和长宽"""    
        self.name = name
        self.up()
        screen.tracer(0)  # 禁用自动更新，提高性能
        self.goto(x - camera.camera_x, y - camera.camera_y)
        if lu_jing is not None:
            resource_path = get_resource_path(lu_jing) if "photos" in lu_jing else lu_jing
            t.register_shape(resource_path)
            if None in xy_biao:
                self.ide = xy_biao.index(None)
                xy_biao[self.ide] = [x, y, side_x, side_y]
                thing_id[self.ide] = self
            else:
                self.ide = len(xy_biao)
                xy_biao.append([x, y, side_x, side_y])
                thing_id.append(self)
            self.shape(lu_jing)
            self.st()
        else:
            if None in xy_biao:
                self.ide = xy_biao.index(None)
                xy_biao[self.ide] = (x, y, side_x, side_y)
                thing_id[self.ide] = self
            else:
                self.ide = len(xy_biao)
                xy_biao.append((x, y, side_x, side_y))
                thing_id.append(self)
        screen.update()  # 一次性更新
        print(f"物体创建完成，名称：{self.name}，编号：{self.ide}，坐标：{x, y}")

    """只用在Thing类中, 没有其他作用"""
    @staticmethod
    def ding_ying_ming_zi() -> str:
        i = 1
        while True:
            if "thing" + str(i) not in name_id:
                return "thing" + str(i)
            i += 1

    def collision(self, name: str | None) -> bool:
        """碰撞检定（限定两个角色的碰撞）
        name: 物体的名字(name_id里的)
        返回True则碰撞, False则不碰撞"""
        if name not in name_id or name is None:
            print(f"物体{self.name}未找到物体{name}")
            return False
        if name is not None:
            i = name_id.index(name)
            if isinstance(xy_biao[i], list) and isinstance(xy_biao[self.ide], list):
                if (xy_biao[i][0] + xy_biao[i][2] / 2 - camera.camera_x > xy_biao[self.ide][0] - xy_biao[self.ide][2] / 2 and  #右x判定
                    xy_biao[i][0] - xy_biao[i][2] / 2 - camera.camera_x < xy_biao[self.ide][0] + xy_biao[self.ide][2] / 2 and  #左x判定
                    xy_biao[i][1] + xy_biao[i][3] / 2 - camera.camera_y > xy_biao[self.ide][1] - xy_biao[self.ide][3] / 2 and  #上y判定
                    xy_biao[i][1] - xy_biao[i][3] / 2 - camera.camera_y < xy_biao[self.ide][1] + xy_biao[self.ide][3] / 2):  #下y判定
                        return True
            return False
   
    def change_shape(self, lu_jing:str, side_x:int, side_y:int) -> None:
        """造型切换
        side_x和side_y:分别是造型碰撞箱的长和宽
        lu_jing:图片路径"""
        screen.tracer(0)  # 禁用自动更新，提高性能
        try:
            resource_path = get_resource_path(lu_jing) if "photos" in lu_jing else lu_jing
            t.register_shape(resource_path)
        except:
            print(f"物体{self.name}的图片路径错误")
            return
        if isinstance(xy_biao[self.ide], list):
            xy_biao[self.ide][2], xy_biao[self.ide][3] = side_x, side_y          
            self.shape(lu_jing)
            self.goto(xy_biao[self.ide][0] - camera.camera_x, xy_biao[self.ide][1] - camera.camera_y)
        screen.update()  # 一次性更新
    
    def _st(self) -> None: 
        """显示造型"""  
        screen.tracer(0)
        self.st()
        screen.update()
        print(f"物体{self.name}显示完成")

    def _ht(self) -> None:
        """隐藏造型"""
        screen.tracer(0)
        self.ht()
        screen.update()
        print(f"物体{self.name}隐藏完成")
   
    def move(self, x:float, y:float) -> None: 
        """移动
        x, y为移动增量"""       
        if isinstance(xy_biao[self.ide], list):
            screen.tracer(0)
            xy_biao[self.ide][0] += x                     
            xy_biao[self.ide][1] += y
            self.goto(xy_biao[self.ide][0] - camera.camera_x, xy_biao[self.ide][1] - camera.camera_y)
            screen.update()
            print(f"物体{self.name}移动完成，坐标：{xy_biao[self.ide][0], xy_biao[self.ide][1]}")
   
    def set_position(self, x, y) -> None:
        """设置xy坐标
        x, y可为None, 若为None则不改变该坐标""" 
        if isinstance(xy_biao[self.ide], list):
            screen.tracer(0)
            if x is not None:          
                xy_biao[self.ide][0] = x
            if y is not None:
                xy_biao[self.ide][1] = y
            self.goto(xy_biao[self.ide][0] - camera.camera_x, xy_biao[self.ide][1] - camera.camera_y)
            screen.update()
            print(f"物体{self.name}设置完成，坐标：{xy_biao[self.ide][0], xy_biao[self.ide][1]}")
    
    """处理删除对象时的清理""" 
    def __del__(self) -> None:
        if hasattr(self, 'ide'):
            xy_biao[self.ide] = None
            thing_id[self.ide] = None
            print(f"物体{self.name}删除完成")
    
    def collision_xy(self, x, y) -> bool:
        """碰撞检定(限定xy坐标)
        x, y: 物体的坐标
        返回True则碰撞, False则不碰撞"""    
        for i in range(len(xy_biao)):
            if isinstance(xy_biao[i], list):
                if (xy_biao[i][0] + xy_biao[i][2] / 2 - camera.camera_x > x and 
                    xy_biao[i][0] - xy_biao[i][2] / 2 - camera.camera_x < x and
                    xy_biao[i][1] + xy_biao[i][3] / 2 - camera.camera_y > y and 
                    xy_biao[i][1] - xy_biao[i][3] / 2 - camera.camera_y < y):
                    return True
        return False

    """刷新xy坐标但不更新屏幕"""
    def flush_xy_no_update(self) -> None:
        if isinstance(xy_biao[self.ide], list):
            self.goto(xy_biao[self.ide][0] - camera.camera_x, xy_biao[self.ide][1] - camera.camera_y)

    def drag_operation(self, activate:bool) -> None:
        """拖动操作
        activate: 是否激活拖动"""
        if activate:
            self.ondrag(self.set_position, 1)
            print(f"物体{self.name}拖动操作已激活")
        else:
            self.ondrag(None)
            print(f"物体{self.name}拖动操作已取消")
        

print("thing.py加载完成")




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
