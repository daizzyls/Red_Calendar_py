import sys
import datetime
from datetime import date , timedelta 
import calendar
from PySide6.QtCore import Qt 
from PySide6.QtWidgets import (
    QVBoxLayout , 
    QWidget , 
    QLabel , 
    QApplication , 
    QMainWindow , 
    QGridLayout , 
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QHBoxLayout,
)

days_week = ["Mon" , "Tue" , "Wed" , "Thu" , "Fri" , "Sat" , "Sun"]

MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


class MonthMatrix():
    @staticmethod
    def getFullFilledMatrix(year : int , month : int ):

        current_matrix = MonthMatrix.getMonthMatrix(year , month)

        next_year = year 
        next_month = month + 1
        if (month == 12):
            next_month = 1
            next_year += 1
        next_matrix = MonthMatrix.getMonthMatrix(next_year , next_month)

        first_day = date(year , month , 1)

        if(first_day.weekday() > 0):
            last_day = first_day - timedelta(days=1)

            while(last_day.weekday() < first_day.weekday()):
                current_matrix[0][last_day.weekday()] = last_day
                last_day -= timedelta(days=1)



        for row in range (len(current_matrix)):
            for col in range (7):
                if(current_matrix[row][col] == 0):
                    current_matrix[row][col] = next_matrix[0][col]
        
        while len(current_matrix) < 6:
            last_date = current_matrix[-1][-1]
            extra_week = [last_date + timedelta(days=i + 1) for i in range(7)]
            current_matrix.append(extra_week)

        return current_matrix

    @staticmethod
    def getMonthMatrix(year : int , month : int , fill_value = 0):

        current = date(year , month , 1) # get first day of month
        week = [fill_value] * current.weekday() # fill the week with empty blocks that are days from the previous month
        month_matrix = []

        while(current.month == month):
            week.append(current)
            
            if(len(week) == 7):
                month_matrix.append(week)
                week = []
            current += timedelta(days=1)

        if week :
            week.extend([fill_value] * (7 - len(week)))
            month_matrix.append(week)
        
        return month_matrix

class ShowMAY(QWidget):
    def __init__(self):
        super().__init__()
        self.layoutMAY = QHBoxLayout(self)
        self.center_layout = QVBoxLayout()
        self.resize(500 , 200)
        self.setupMonthAndYear()

    def setupMonthAndYear(self):

        self.left_button = QPushButton('<')
        self.right_button = QPushButton('>')
        self.right_button.setFixedWidth(45)
        self.left_button.setFixedWidth(45)
        

        year = datetime.date.today().year
        month = datetime.date.today().month
 
        month_label = QLabel(MONTHS[month - 1])
        year_label = QLabel(f"{year}")
        month_label.setAlignment(Qt.AlignCenter)
        year_label.setAlignment(Qt.AlignCenter)

        self.center_layout.addWidget(month_label)
        self.center_layout.addWidget(year_label)
        
        self.layoutMAY.addWidget(self.left_button)
        self.layoutMAY.addStretch()
        self.layoutMAY.addLayout(self.center_layout)
        self.layoutMAY.addStretch()
        self.layoutMAY.addWidget(self.right_button)


class CalendarGrid(QWidget):

    def __init__(self , year : int , month : int , rows : int = 6 , cols : int = 7):
        super().__init__()
        self.rows = rows
        self.cols = cols
        self.buttons = []
        self.resize(200, 200)
        self.grid_layout = QGridLayout(self)
        self.setupGrid()
        self.updateGrid(year , month)
    
    def setupGrid(self):
        for col , day_name in enumerate(days_week):
            label = QLabel(day_name)
            label.setAlignment(Qt.AlignCenter)
            self.grid_layout.addWidget(label , 0 , col)

        for row in range(self.rows):
            row_buttons = []
            for col in range(self.cols):
                butt = QPushButton()
                butt.setSizePolicy(QSizePolicy.Expanding , QSizePolicy.Expanding)
                self.grid_layout.addWidget(butt  , row + 1 , col)
                row_buttons.append(butt)
            self.buttons.append(row_buttons)

    def updateGrid(self , year : int , month : int):
        matrix = MonthMatrix.getFullFilledMatrix(year , month)
        for row in range(self.rows):
            for col in range(self.cols):
                cell_date = matrix[row][col]
                butt = self.buttons[row][col]
                butt.setText(f"{cell_date.day}")

                butt.setProperty("cell_date" , cell_date)

                if cell_date.month == month:
                    butt.setStyleSheet("color : black ; font-weight: bold;")
                else:
                    butt.setStyleSheet("color: grey ; font-weight: normal;")

    

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        today = datetime.date.today()
        self.curr_year = today.year
        self.curr_month = today.month

        self.setWindowTitle("Calendar")
        self.resize(500 , 200)

        container = QWidget()
        self.main_layout = QVBoxLayout(container)

        self.grid = CalendarGrid(self.curr_year , self.curr_month)
        self.layout_may = ShowMAY()

        self.main_layout.addWidget(self.layout_may)
        self.main_layout.addWidget(self.grid)
        
        self.setCentralWidget(container)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec())


# variable -- если одно слово
# vari_able -- если больше
# newFunction -- функции где больше одного слова
# Function -- если одно слово
# ClassName -- названия классов
# CONST -- названия констант
