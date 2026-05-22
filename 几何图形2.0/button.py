
import sys
import os
import turtle as t

def get_resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

from thing import *
from toolbar import *

lu_jing = get_resource_path("photos/")
choose_toolbar = {"按点":1, "按线段":2, "按射线":3, "按直线":4}
title = {"点":"添加点", "线段":"添加线段", "射线":"添加射线", "直线":"添加直线"}
hint = {"点":"输入一个字母、数字或文字", "线段":"输入线段的一个端点", "射线":"输入射线的起点端点", "直线":"输入直线的一个点"}


dian = []
dian_xy = []
xian = []
she = []
zhi = []
point = []

# 创建一个全局的 turtle 对象来显示所有点的名字
name_turtle = None

# 创建一个全局的 turtle 对象来绘制所有线段
line_turtle = None

# 创建一个全局的 turtle 对象来绘制所有射线
ray_turtle = None

# 创建一个全局的 turtle 对象来绘制所有直线
straight_line_turtle = None


class Point(Thing):
    def __init__(self, width: int, height: int, name: str | None, lu_jing:str | None, x:float = 0, y: float = 0):
        super().__init__(name, x, y, width, height, lu_jing)
        self._st() 
        self.ondrag(self.drop_move)
        self.onrelease(self.drop_end)
        # 显示点的名字
        self.show_name()
    
    @staticmethod
    def refreshs() -> None:
        for i in range(len(point)):
            point[i].change_shape(os.path.join(os.path.abspath("./photos"), "drop/点.gif"), 10, 10)

    def drop_move(self, x, y) -> None:
        """
        拖动操作
        """
        # 检查是否是第一次拖动
        if not hasattr(self, 'is_dragging') or not self.is_dragging:
            # 标记为正在拖动
            self.is_dragging = True
            # 将当前点切换为圆圈图片
            self.change_shape(os.path.join(os.path.abspath("./photos"), "drop/圆圈.gif"), 10, 10)
            # 将其他点切换为点图片
            for p in point:
                if p != self:
                    p.change_shape(os.path.join(os.path.abspath("./photos"), "drop/点.gif"), 10, 10)
            print(f"物体{self.name}开始拖动")
        
        screen.update()
        # 计算边界
        left_bound = -screen.window_width() / 2 + 400  # 左侧选择栏右侧边界
        top_bound = screen.window_height() / 2 - 80  # 顶部帮助栏底部边界
        
        # 限制 x 坐标不超过左侧边界
        if x <= left_bound:
            x = left_bound
        
        # 限制 y 坐标不超过顶部边界
        if y > top_bound:
            y = top_bound
        
        # 移动点到限制后的位置
        self.goto(x, y)
        
        # 更新 xy_biao 中的坐标
        if hasattr(self, 'ide') and self.ide < len(xy_biao):
            xy_biao[self.ide][0] = x + camera.camera_x
            xy_biao[self.ide][1] = y + camera.camera_y
        # 实时更新点的名字位置
        self.show_name()
        # 实时更新线段
        Point.draw_lines()
        # 实时更新射线
        Point.draw_rays()
        # 实时更新直线
        Point.draw_straight_lines()
        print(f"物体{self.name}拖动到坐标：{x, y}")

    def drop_end(self, x, y) -> None:
        """
        拖动结束时的操作
        """
        # 标记为拖动结束
        self.is_dragging = False
        # 拖动结束后，保持圆圈图片，不切换回点图片
        print(f"物体{self.name}拖动结束")
        # 更新点的名字显示位置
        self.show_name()
        # 更新线段
        Point.draw_lines()
        # 更新射线
        Point.draw_rays()
        # 更新直线
        Point.draw_straight_lines()
        return x,y
    
    def show_name(self) -> None:
        """
        在点的左上角显示点的名字
        """
        global name_turtle
        import turtle as t
        # 初始化全局的 name_turtle 对象（如果还没有初始化）
        if name_turtle is None:
            name_turtle = t.Turtle()
            name_turtle.hideturtle()
            name_turtle.up()
        # 清除之前显示的所有名字
        name_turtle.clear()
        # 根据点的数量调整名字与点的距离
        point_count = len(point)
        # 点的数量越多，名字与点的距离越小
        if point_count <= 5:
            # 点数量较少，使用较大的距离
            text_offset_x = -15
            text_offset_y = 10
        elif point_count <= 10:
            # 点数量中等，使用中等距离
            text_offset_x = -12
            text_offset_y = 8
        else:
            # 点数量较多，使用较小的距离
            text_offset_x = -8
            text_offset_y = 6
        # 显示所有点的名字
        for p in point:
            # 获取点的当前位置
            x, y = p.position()
            # 计算文字的位置（点的左上角）
            text_x = x + text_offset_x
            text_y = y + text_offset_y
            # 移动到新的位置并显示名字
            name_turtle.goto(text_x, text_y)
            name_turtle.color("black")
            name_turtle.write(p.name, align="center", font=("Arial", 20, "normal"))
        
    @staticmethod
    def draw_lines() -> None:
        """
        绘制所有线段
        """
        global line_turtle
        import turtle as t
        # 初始化全局的 line_turtle 对象（如果还没有初始化）
        if line_turtle is None:
            line_turtle = t.Turtle()
            line_turtle.hideturtle()
            line_turtle.up()
        # 清除之前绘制的所有线段
        line_turtle.clear()
        # 遍历所有线段
        for line in xian:
            if isinstance(line, list) and len(line) >= 2:
                # 获取线段的两个端点名称
                start_name = line[0]
                end_name = line[1]
                # 找到对应的点对象
                start_point = None
                end_point = None
                for p in point:
                    if p.name == start_name:
                        start_point = p
                    elif p.name == end_name:
                        end_point = p
                    if start_point and end_point:
                        break
                # 如果找到了两个点，绘制线段
                if start_point and end_point:
                    line_turtle.up()
                    line_turtle.goto(start_point.position())
                    line_turtle.down()
                    line_turtle.goto(end_point.position())
                    line_turtle.up()
    
    @staticmethod
    def draw_rays() -> None:
        """
        绘制所有射线
        """
        global ray_turtle
        import turtle as t
        # 初始化全局的 ray_turtle 对象（如果还没有初始化）
        if ray_turtle is None:
            ray_turtle = t.Turtle()
            ray_turtle.hideturtle()
            ray_turtle.up()
        # 清除之前绘制的所有射线
        ray_turtle.clear()
        # 遍历所有射线
        for ray in she:
            if isinstance(ray, list) and len(ray) >= 2:
                # 获取射线的起点和方向点名称
                start_name = ray[0]
                direction_name = ray[1]
                # 找到对应的点对象
                start_point = None
                direction_point = None
                for p in point:
                    if p.name == start_name:
                        start_point = p
                    elif p.name == direction_name:
                        direction_point = p
                    if start_point and direction_point:
                        break
                # 如果找到了两个点，绘制射线
                if start_point and direction_point:
                    # 计算射线的方向向量
                    start_x, start_y = start_point.position()
                    direction_x, direction_y = direction_point.position()
                    # 计算方向向量的长度
                    dx = direction_x - start_x
                    dy = direction_y - start_y
                    # 计算单位向量
                    length = (dx**2 + dy**2)**0.5
                    if length > 0:
                        unit_dx = dx / length
                        unit_dy = dy / length
                        # 计算射线的终点（延伸到屏幕边缘，但不超过左侧选择栏和顶部帮助栏）
                        screen_width = screen.window_width()
                        screen_height = screen.window_height()
                        # 计算延伸长度，确保射线超出屏幕范围
                        extend_length = max(screen_width, screen_height) * 3
                        # 计算终点坐标
                        end_x = start_x + unit_dx * extend_length
                        end_y = start_y + unit_dy * extend_length
                        # 限制终点不超过左侧选择栏（选择栏右侧边界）
                        left_bar_right = -screen.window_width() / 2 + 400
                        if end_x < left_bar_right:
                            # 计算射线与选择栏右侧边界的交点
                            if dx != 0:
                                # 计算射线到达选择栏右侧边界所需的长度
                                t = (left_bar_right - start_x) / dx
                                if t > 0:  # 确保交点在射线方向上
                                    end_x = left_bar_right
                                    end_y = start_y + dy * t
                        # 限制终点不超过顶部帮助栏（帮助栏底部边界）
                        top_bar_bottom = screen.window_height() / 2 - 80  # 假设帮助栏高度为80
                        if end_y > top_bar_bottom:
                            # 计算射线与帮助栏底部边界的交点
                            if dy != 0:
                                # 计算射线到达帮助栏底部边界所需的长度
                                t = (top_bar_bottom - start_y) / dy
                                if t > 0:  # 确保交点在射线方向上
                                    end_x = start_x + dx * t
                                    end_y = top_bar_bottom
                        # 绘制射线
                        ray_turtle.up()
                        ray_turtle.goto(start_x, start_y)
                        ray_turtle.down()
                        # 设置线条宽度，使射线更明显
                        ray_turtle.width(2)
                        ray_turtle.goto(end_x, end_y)
                        ray_turtle.width(1)
                        ray_turtle.up()
    
    @staticmethod
    def draw_straight_lines() -> None:
        """
        绘制所有直线
        """
        global straight_line_turtle
        import turtle as t
        # 初始化全局的 straight_line_turtle 对象（如果还没有初始化）
        if straight_line_turtle is None:
            straight_line_turtle = t.Turtle()
            straight_line_turtle.hideturtle()
            straight_line_turtle.up()
        # 清除之前绘制的所有直线
        straight_line_turtle.clear()
        # 遍历所有直线
        for straight_line in zhi:
            if isinstance(straight_line, list) and len(straight_line) >= 2:
                # 获取直线的两个点名称
                point1_name = straight_line[0]
                point2_name = straight_line[1]
                # 找到对应的点对象
                point1 = None
                point2 = None
                for p in point:
                    if p.name == point1_name:
                        point1 = p
                    elif p.name == point2_name:
                        point2 = p
                    if point1 and point2:
                        break
                # 如果找到了两个点，绘制直线
                if point1 and point2:
                    # 获取两个点的坐标
                    x1, y1 = point1.position()
                    x2, y2 = point2.position()
                    # 计算直线的方向向量
                    dx = x2 - x1
                    dy = y2 - y1
                    # 计算单位向量
                    length = (dx**2 + dy**2)**0.5
                    if length > 0:
                        # 计算直线的两个端点（延伸到屏幕边缘，但不超过左侧选择栏和顶部帮助栏）
                        screen_width = screen.window_width()
                        screen_height = screen.window_height()
                        # 限制终点不超过左侧选择栏（选择栏右侧边界）
                        left_bar_right = -screen.window_width() / 2 + 400
                        # 限制终点不超过顶部帮助栏（帮助栏底部边界）
                        top_bar_bottom = screen.window_height() / 2 - 80  # 假设帮助栏高度为80
                        # 限制终点不超过右侧边界
                        right_bound = screen.window_width() / 2
                        # 限制终点不超过底部边界
                        bottom_bound = -screen.window_height() / 2
                        
                        # 计算直线与边界的交点
                        def get_intersection(x0, y0, dx, dy, xmin, xmax, ymin, ymax):
                            # 计算直线与边界的交点
                            t_values = []
                            # 与左边界的交点
                            if dx != 0:
                                t = (xmin - x0) / dx
                                if t >= 0:
                                    y = y0 + dy * t
                                    if y >= ymin and y <= ymax:
                                        t_values.append((t, xmin, y))
                            # 与右边界的交点
                            if dx != 0:
                                t = (xmax - x0) / dx
                                if t >= 0:
                                    y = y0 + dy * t
                                    if y >= ymin and y <= ymax:
                                        t_values.append((t, xmax, y))
                            # 与下边界的交点
                            if dy != 0:
                                t = (ymin - y0) / dy
                                if t >= 0:
                                    x = x0 + dx * t
                                    if x >= xmin and x <= xmax:
                                        t_values.append((t, x, ymin))
                            # 与上边界的交点
                            if dy != 0:
                                t = (ymax - y0) / dy
                                if t >= 0:
                                    x = x0 + dx * t
                                    if x >= xmin and x <= xmax:
                                        t_values.append((t, x, ymax))
                            # 选择最小的t值，即最近的交点
                            if t_values:
                                t_values.sort()
                                return t_values[0][1], t_values[0][2]
                            return x0, y0
                        # 计算两个方向的交点
                        # 从点1向反方向延伸
                        end1_x, end1_y = get_intersection(x1, y1, -dx, -dy, left_bar_right, right_bound, bottom_bound, top_bar_bottom)
                        # 从点2向正方向延伸
                        end2_x, end2_y = get_intersection(x2, y2, dx, dy, left_bar_right, right_bound, bottom_bound, top_bar_bottom)
                        
                        # 绘制直线
                        straight_line_turtle.up()
                        straight_line_turtle.goto(end1_x, end1_y)
                        straight_line_turtle.down()
 
                        straight_line_turtle.width(3)  # 增加线条宽度
                        straight_line_turtle.goto(end2_x, end2_y)
                        straight_line_turtle.width(1)
                        straight_line_turtle.up()
        # 刷新屏幕，确保直线显示
        screen.update()
   
    @staticmethod
    def app_point(name:str) -> None:
        """
        添加点
        """
        # 创建新点
        new_point = Point(width=10, height=10, name=name, lu_jing=os.path.join(os.path.abspath("./photos"), "drop/点.gif"))
        # 将新点添加到 point 列表
        point.append(new_point)
        # 显示所有点的名字
        new_point.show_name()
        
"""按钮类
- x: float ：按钮的 x 坐标，类型为浮点数。
- y: float ：按钮的 y 坐标，类型为浮点数。
- width: int ：按钮的宽度，类型为整数。
- height: int ：按钮的高度，类型为整数。
- name: str | None ：按钮的名称，类型为字符串或 None 。
- title: str | None ：按钮的标题（显示文本），类型为字符串或 None 。
- hint: str | None ：按钮的提示信息，类型为字符串或 None 。"""
class Button(Thing):
    def __init__(self, x:float, y: float, width: int, height: int, name: str | None, lu_jing:str | None):
        super().__init__(name, x, y, width, height, lu_jing)
        self._ht()
        self.onclick(self.dian_ji)

    """查看f是否在dian列表中"""
    @staticmethod
    def be_in(f:str) -> bool:
        if f in dian:
            return True
        else:
            return False
    
    """添加点, 返回提示"""
    @staticmethod
    def app_dian(f:str) -> str | None:
        if Button.be_in(f):
            return f+"点已存在" 
        else:
            dian.append(f)
            Point.app_point(f)
            print(f+"点已添加")
            return None
    
    def two_txt(self, title2:str, ti_shi:str, a:str, lists) -> None | str | bool:
        f = screen.textinput(title=title[self.name], prompt=title2+"\n"+"上一个端点是"+str(a)+"\n"+str(ti_shi))
        if f is False:
            return False
        elif Button.be_in(f):
            lists.append([a, f])
            print(str(a)+"和"+str(f)+"已添加")
            return True
        else:
            return f + "点不存在"

    def app_xian(self, f:str) -> bool | str | None:
        if Button.be_in(f):
            ti_shi = None
            while True:
                ti_shi = self.two_txt("输入线段的另一个端点", ti_shi, f, xian)
                if ti_shi is False:
                    return False
                elif ti_shi is True:
                    # 绘制线段
                    Point.draw_lines()
                    return None
        else:
            return f + "点不存在"
    
    def app_she(self, f:str) -> bool | str | None:
        if Button.be_in(f):
            ti_shi = None
            while True:
                ti_shi = self.two_txt("输入射线的另一个端点", ti_shi, f, she)
                if ti_shi is False:
                    return False
                elif ti_shi is True:
                    # 绘制射线
                    Point.draw_rays()
                    return None
        else:
            return f + "点不存在"
    
    def app_zhi(self, f:str) -> bool | str | None:
        if Button.be_in(f):
            ti_shi = None
            while True:
                ti_shi = self.two_txt("输入直线的另一个点", ti_shi, f, zhi)
                if ti_shi is False:
                    return False
                elif ti_shi is True:
                    # 绘制直线
                    Point.draw_straight_lines()
                    return None
        else:
            return f + "点不存在"
    
    """提问文本，添加东西"""
    def txt_wen(self, ti_shi:str | None) -> bool:
        f = screen.textinput(title=title[self.name], prompt=hint[self.name]+"\n"+str(ti_shi))
        if f is False or f is None:
            return False
        else:
            if self.name == "点":
                ti_shi = Button.app_dian(f)
            elif self.name == "线段":
                ti_shi = self.app_xian(f)
                Point.draw_lines()
            elif self.name == "射线":
                ti_shi = self.app_she(f)
                Point.draw_rays()
            elif self.name == "直线":
                ti_shi = self.app_zhi(f)
                Point.draw_straight_lines()
        
        if ti_shi is None:
            return True
        return self.txt_wen(ti_shi)

    """当被点击,提问文本"""
    def dian_ji(self, x, y) -> int:
        print(self.name+"按钮被点击")
        self.txt_wen(None)
        print("点击完成")
        return x, y

    def refresh(self):
        if choose_toolbar["按"+str(self.name)] != toolbar.toolbar_tai:
            self._ht()
        elif choose_toolbar["按"+str(self.name)] == toolbar.toolbar_tai:
            self._st()    

def refresh() -> None:
    for i in range(4, 8):
        button[i].refresh()


class ChooseButton(Thing):
    def __init__(self, x:float, y: float, width: int, height: int, name: str | None, lu_jing:str | None):
        super().__init__(name, x, y, width, height, lu_jing)
        self.onclick(self.dian_ji)
    
    "被点击时,切换toolbar的状态"
    def dian_ji(self, x, y):
        if toolbar.toolbar_tai != choose_toolbar[self.name]:
            toolbar.toolbar = True
            toolbar.toolbar_tai = choose_toolbar[self.name]
        else:
            toolbar.toolbar = False
            toolbar.toolbar_tai = 0
        toolbar.build_toolbar()
        refresh()
        return x, y



button = [ChooseButton(x=-screen.window_width()/2+40, y=screen.window_height()/2-79, width=100, height=75, name="按点", lu_jing=os.path.join(lu_jing, "button\按点.gif")),
          ChooseButton(x=-screen.window_width()/2+40, y=screen.window_height()/2-134, width=100, height=75, name="按线段", lu_jing=os.path.join(lu_jing, "button\按线段.gif")),
          ChooseButton(x=-screen.window_width()/2+40, y=screen.window_height()/2-189, width=100, height=75, name="按射线", lu_jing=os.path.join(lu_jing, "button\按射线.gif")),     
          ChooseButton(x=-screen.window_width()/2+40, y=screen.window_height()/2-244, width=100, height=75, name="按直线", lu_jing=os.path.join(lu_jing, "button\按直线.gif")),
          Button(x=-screen.window_width()/2+185, y=screen.window_height()/2-103, width=200, height=94, name="点", lu_jing=os.path.join(lu_jing, "button\添加点.gif")),
          Button(x=-screen.window_width()/2+185, y=screen.window_height()/2-103, width=200, height=94, name="线段", lu_jing=os.path.join(lu_jing, "button\添加线段.gif")),
          Button(x=-screen.window_width()/2+185, y=screen.window_height()/2-103, width=200, height=94, name="射线", lu_jing=os.path.join(lu_jing, "button\添加射线.gif")),
          Button(x=-screen.window_width()/2+185, y=screen.window_height()/2-103, width=200, height=94, name="直线", lu_jing=os.path.join(lu_jing, "button\添加直线.gif")),
          ]

# 添加点击屏幕的事件处理，当点击屏幕时将所有点切换回点图片
def screen_click(x, y):
    """
    点击屏幕时的操作
    """
    # 将所有点切换为点图片
    for p in point:
        p.change_shape(os.path.join(os.path.abspath("./photos"), "drop/点.gif"), 10, 10)
    # 更新线段显示
    Point.draw_lines()
    # 更新射线显示
    Point.draw_rays()
    # 更新直线显示
    Point.draw_straight_lines()
    print("屏幕被点击，所有点已切换为点图片")
    return x, y

# 注册点击事件处理
screen.onclick(screen_click)
t.done()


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
