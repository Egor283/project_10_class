import numpy as np
import matplotlib.pyplot as plt
from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from description_root_function_design import Description_root_function_design


class Description_root_function(QWidget, Description_root_function_design):
    def __init__(self, k, b):
        super().__init__()
        self.move(525, 540)
        if k == '1':
            self.k_label = ''
            self.k = '1'
        elif k == '-1':
            self.k_label = '-'
            self.k = '-1'
        else:
            self.k_label = k
            self.k = self.k_label
        self.b = b
        self._fig = None
        self.setupUi(self)
        self.initUi()

    def initUi(self):
        self.pushButton.clicked.connect(self.doo)
        k, b = float(self.k), float(self.b)
        plt.close('all')
        if k and b:
            if b > 0:
                self.label.setText(
                    f'y = √{self.k_label}x + {self.b}; функция корня, графиком является полупарабола')
            else:
                self.label.setText(
                    f'y = √{self.k_label}x - {self.b[1:]}; функция корня, графиком является полупарабола')
        elif k and not b:
            self.label.setText(
                f'y = √{self.k_label}x; функция корня, графиком является полупарабола')
        else:
            self.label.setText(
                f'y = √({self.b}); функция корня, графиком является полупарабола')
        if k > 0:
            self.label_3.setText('f(x) ↗ возрастает')
            self.label_2.setText(f'D(f) x = [0;+∞); E(f) y = [{b};+∞)')
        elif k < 0:
            self.label_3.setText('f(x) ↘ убывает')
            self.label_2.setText(f'D(f) x = (-∞;0]; E(f) y = [{b};+∞)')
        self.label_4.setText(f'Пересечение с осью y (0;{b})')
        if b == 0:
            self.label_5.setText('y = 0 при x = 0; (0;0)')
        elif b < 0:
            x_0 = b ** 2 / k
            self.label_5.setText(f'y = 0 при x = {round(x_0, 2)}; ({round(x_0, 2)};0)')
        else:
            self.label_5.setText('Нулей не существует')
        x_full = np.linspace(-20, 20, 10000)
        if k > 0:
            mask = x_full >= 0
        elif k < 0:
            mask = x_full <= 0
        else:
            mask = np.ones_like(x_full, dtype=bool)
        x = x_full[mask]
        y = np.sqrt(k * x) + b
        self._fig, ax = plt.subplots()
        ax.set_ylim(-20, 20)
        ax.set_xlim(-20, 20)
        self._fig.set_size_inches(5, 4)
        ax.grid()
        plt.axhline(0, color='black', linewidth=0.5)
        plt.axvline(0, color='black', linewidth=0.5)
        plt.xlabel('Ось x', fontsize=14)
        plt.ylabel('Ось y', fontsize=14)
        plt.title('График', fontsize=14)
        self._fig.canvas.manager.window.move(515, 75)
        ax.plot(x, y)
        plt.show(block=False)


    def doo(self):
        plt.close()
        self.close()