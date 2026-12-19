# Handling file and folder paths
import os

from webbrowser import open_new

# Import the relevant classes
from PyQt6.QtGui import QIcon, QPainter, QPen, QAction, QPixmap, QFont, QColor, QFontDatabase, QMovie
from PyQt6.QtCore import Qt, QPoint, pyqtSignal
from PyQt6.QtWidgets import QWidget
from PyQt6.QtWidgets import QScrollArea
from PyQt6.QtWidgets import *
import sys
import csv
import random

# Define a class named 'DrawingStatusWindow', and inherits the functionality of QMainWindow
class DrawingStatusWindow(QMainWindow):

    #Add a close signal to DrawingStatusWindow
    #Its function is to send a notification to the main window when the Drawing Status window is closed.
    closed = pyqtSignal()   # Documentation: https://www.pythontutorial.net/pyqt/pyqt-signals-slots/

    #Initialization method
    def __init__(self):
        super().__init__()

        # Set the size and position of the 'Drawing Status' window
        self.setWindowTitle("Drawing Status")
        self.setGeometry(28, 50, 470, 100)

        # change the text and font characteristics within the window.
        self.setStyleSheet("background-color: white; color: black;")

        # Created a central control and set its background to fluorescent yellow.
        # Explanation->   centralWidget: The central content area of the status window.
        # Explanation->   QVBoxLayout: Arrange the controls vertically.
        centralWidget = QWidget()
        centralWidget.setStyleSheet("background-color: #D7FF4F;")
        layout = QVBoxLayout(centralWidget)

        # create a semi-transparent white panel
        # Explanation->  infoPanel: A semi-transparent white panel containing two lines of status text.
        infoPanel = QWidget()
        infoPanel.setStyleSheet("background-color: rgba(255, 255, 255, 180);")
        panelLayout = QVBoxLayout(infoPanel)

        # Create game state tags
        # Explanation->   QLabel: Display text information.
        self.statusLabel = QLabel("Game Status: Not Started")
        panelLayout.addWidget(self.statusLabel)

        # Create current player tag
        self.playerLabel = QLabel("Current Player: None")
        panelLayout.addWidget(self.playerLabel)
        layout.addWidget(infoPanel)

        # Set the central widget created above as the central content area of the window.
        self.setCentralWidget(centralWidget)

    # add an update method
    # Explanation of the two parameters below: (1) status: Current game state. (2) player: Current player, such as Player 1/Player 2.
    def updateStatus(self, status, player):
        self.statusLabel.setText("Game Status: " + status)
        self.playerLabel.setText("Current Player: " + player)

    # Handle window close events
    # Explanation->    self.closed.emit(): Emit a custom signal to notify objects connected to this signal.
    # Explanation->    event.accept(): Accept the window-close event, allowing the window to close.
    def closeEvent(self, event): # Documentation: https://doc.qt.io/qt-6/qcloseevent.html
        self.closed.emit()
        event.accept()


# Define a class named 'HelpWindow', and inherits the functionality of QMainWindow
class HelpWindow(QMainWindow):

    #Add a close signal to HelpWindow
    closed = pyqtSignal() # Documentation: https://www.pythontutorial.net/pyqt/pyqt-signals-slots/

    # Initialize window
    def __init__(self):
        super().__init__()

        # Set the size and position of the 'Help' window
        self.setWindowTitle("Help")
        self.setGeometry(28, 180, 470, 611)

        # Change "Help" to black text on a white background
        self.setStyleSheet("background-color: white; color: black;")

        # Create a central control and a pink background
        centralWidget = QWidget()
        centralWidget.setStyleSheet("background-color: #FF80CC;")

        # Create a semi-transparent white panel
        infoPanel = QWidget()
        infoPanel.setStyleSheet("background-color: rgba(255, 255, 255, 180);")
        panelLayout = QVBoxLayout(infoPanel)

        # create a scrollable area (allows for scrolling with the mouse to view longer text content)
        # Explanation->    QScrollArea: Allow users to scroll through longer help content.
        # Explanation->    setWidgetResizable(True): Allow content controls within a scrolling area to resize based on the scrolling area.
        scrollArea = QScrollArea() # Documentation: https://doc.qt.io/qt-6//qscrollarea.html
        scrollArea.setWidgetResizable(True)
        scrollArea.setStyleSheet("background: transparent; border: none;")

        # Create a vertical layout and set it on the central widget.
        layout = QVBoxLayout(centralWidget)

        # Create 'Help' text
        # Explanation: The <h2>, <h3>, <p>, and <b> elements here are HTML formatting tags used to control the appearance of headings, paragraphs, and bold text.
        helpText = QLabel(
            "<h2>Pictionary Game Help</h2>"


            "<h3>How to Play</h3>"
            "<p>Players take turns drawing a word while the other player tries to guess it.</p>"

            "<h3>Game Controls</h3>"
            "<p><b>Start Game:</b> Start a new game and receive a word.</p>"
            "<p><b>Skip Game:</b> Skip the current word and switch players.</p>"
            "<p><b>Correct Guess:</b> Confirm that the word has been guessed correctly.</p>"
            "<p><b>End Game:</b> End the current game and display the result.</p>"

            "<h3>Scoring Rules</h3>"
            "<p>When a word is guessed correctly, the current drawer receives 2 points "
            "and the other player receives 1 point.</p>"
            "<p>Skipping a word does not award points.</p>"

            "<h3>Drawing Tools</h3>"
            "<p>Choose different brush sizes and colours to draw.</p>"
            "<p>Use Clear to erase the drawing, Save to save it, "
            "and Open to load an image.</p>"

            "<h3>Difficulty Modes</h3>"
            "<p>Choose Easy Mode or Hard Mode from the Difficulty menu.</p>"
        )

        # Set text wrapping and add to the panel
        helpText.setWordWrap(True)
        panelLayout.addWidget(helpText)

        # Place the panel into the scrolling area
        scrollArea.setWidget(infoPanel)
        layout.addWidget(scrollArea)

        # Set central control
        self.setCentralWidget(centralWidget)
        self.setCentralWidget(centralWidget)

    # Handle window close events
    # When the main window(the PictionaryGame window) is closed, the 'Help' window will also close.
    def closeEvent(self, event):
        self.closed.emit()
        event.accept()


# Define the main window class named 'PictionaryGame'
class PictionaryGame(QMainWindow):

    def __init__(self):


        #Set the resource file path
        # Explanation->    Get the location of the icons folder
        iconPath = os.path.join(os.path.dirname(__file__), "icons")
        super().__init__()

        # Load custom font
        # fontPath: Get the location of a custom font file
        fontPath = os.path.join(iconPath, "Fonts", "Caveat-VariableFont_wght.ttf")
        fontID = QFontDatabase.addApplicationFont(fontPath)  # Documentation: https://doc.qt.io/qt-6/qfontdatabase.html


        # Load CSS stylesheet
        stylePath = os.path.join(os.path.dirname(__file__), "style.css")

        with open(stylePath, "r", encoding="utf-8") as styleFile:
            QApplication.instance().setStyleSheet(styleFile.read()) # Documentation: https://doc.qt.io/qt-6/qapplication.html

        # Set the main window title, size and position
        self.setWindowTitle("Pictionary Game - A2 Template")
        self.setGeometry(500, 50, 1000, 742)

        # image settings (default)
        self.image = QPixmap("./icons/canvas.png")  # documentation: https://doc.qt.io/qt-6/qpixmap.html
        self.image.fill(Qt.GlobalColor.white)  # documentation: https://doc.qt.io/qt-6/qpixmap.html#fill

        # draw settings (default)
        self.drawing = False
        self.brushSize = 3
        self.brushLabel = "3px"
        self.brushColor = Qt.GlobalColor.black  # documentation: https://doc.qt.io/qt-6/qt.html#GlobalColor-enum

        # reference to last point recorded by mouse
        self.lastPoint = QPoint()  # documentation: https://doc.qt.io/qt-6/qpoint.html

        # Create toolbar
        toolbar = QToolBar("Main Toolbar", self)
        self.addToolBar(toolbar)


        # Open button
        openAction = QAction(QIcon(os.path.join(iconPath, "open.png")), "Open (Ctrl+O)", self)
        openAction.setShortcut("Ctrl+O")

        # Explanation->    When the user triggers the Open action, the `self.open()` method is called.
        openAction.triggered.connect(self.open)

        toolbar.addAction(openAction)

        # Add a divider line
        toolbar.addSeparator()

        # Save button
        saveAction = QAction(QIcon(os.path.join(iconPath, "save.png")), "Save  (Ctrl+S)", self)
        saveAction.setShortcut("Ctrl+S")
        saveAction.triggered.connect(self.save)  # Documentation: https://doc.qt.io/qt-6.12/signalsandslots.html
        toolbar.addAction(saveAction)

        # Add a divider line
        toolbar.addSeparator()

        # Clear button
        clearAction = QAction(QIcon(os.path.join(iconPath, "clear.png")), "Clear  (Ctrl+L)", self)
        clearAction.setShortcut("Ctrl+L")
        clearAction.triggered.connect(self.clear)
        toolbar.addAction(clearAction)

        # Add a divider line
        toolbar.addSeparator()

        # Exit button
        exitAction = QAction(QIcon(os.path.join(iconPath, "exit.png")), "Exit  (Ctrl+Q)", self)
        exitAction.setShortcut("Ctrl+Q")
        exitAction.triggered.connect(self.close)
        toolbar.addAction(exitAction)

        # Add a divider line
        toolbar.addSeparator()

        # Display text beside icons
        toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        starIcon = QIcon(os.path.join(iconPath, "star.png"))
        # brush thickness (enable to change the brush thickness.)
        self.threepxAction = QAction(starIcon,"3px", self)
        self.threepxAction.triggered.connect(self.threepx)
        toolbar.addAction(self.threepxAction)

        #Add a divider line
        toolbar.addSeparator()

        self.fivepxAction = QAction("5px", self)
        self.fivepxAction.triggered.connect(self.fivepx)
        toolbar.addAction(self.fivepxAction)

        #Add a divider line
        toolbar.addSeparator()

        self.tenpxAction = QAction("10px", self)
        self.tenpxAction.triggered.connect(self.tenpx)
        toolbar.addAction(self.tenpxAction)

        #Add a divider line
        toolbar.addSeparator()

        self.twentypxAction = QAction("20px", self)
        self.twentypxAction.triggered.connect(self.twentypx)
        toolbar.addAction(self.twentypxAction)

        #Add a divider line
        toolbar.addSeparator()


        # brush colors
        self.colorAction = QAction("Color: black", self)
        self.colorAction.triggered.connect(self.chooseColor)
        toolbar.addAction(self.colorAction)



        # Side Dock
        self.dockInfo = QDockWidget("Game Info", self)   # Documentation: https://doc.qt.io/qt-6/qdockwidget.html
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dockInfo)

        #widget inside the Dock
        playerInfo = QWidget()
        self.sideDock = QVBoxLayout()
        playerInfo.setLayout(self.sideDock)
        playerInfo.setMaximumSize(210, 480)
        playerInfo.setStyleSheet("color: black;")
        self.playerInfo = playerInfo
        # Create a transparent white panel
        self.infoPanel = QWidget(playerInfo)
        self.infoPanel.setStyleSheet("background-color: rgba(255, 255, 255, 180);")
        self.infoPanel.setGeometry(5,8, 200, 470)

        # Greate a GIF background
        self.backgroundLabel = QLabel(playerInfo)
        self.backgroundMovie = QMovie(os.path.join(iconPath, "window-background.gif"))  # Document: https://doc.qt.io/qtforpython-6/PySide6/QtGui/QMovie.html
        self.backgroundLabel.setMovie(self.backgroundMovie)
        self.backgroundLabel.setScaledContents(True)
        self.backgroundMovie.start()
        self.backgroundLabel.lower()

        #add controls to custom widget
        self.turnLabel = QLabel("The current turn is:-")
        self.sideDock.addWidget(self.turnLabel)
        self.sideDock.addSpacing(20)
        self.sideDock.addWidget(QLabel("Scores:"))
        self.player1Label = QLabel("Player 1: 0")
        self.player2Label = QLabel("Player 2: 0")
        self.difficultyLabel = QLabel("Current Difficulty: Easy")
        self.sideDock.addWidget(self.player1Label)
        self.sideDock.addWidget(self.player2Label)
        self.sideDock.addWidget(self.difficultyLabel)
        self.sideDock.addStretch(1)

        # Start Game Button
        self.startButton = QPushButton("Start Game")
        self.startButton.clicked.connect(self.startGame) # Documentation: self.startButton.clicked.connect(self.startGame)
        self.sideDock.addWidget(self.startButton)

        # Add skip turn button
        self.skipButton = QPushButton("Skip Game")
        self.skipButton.clicked.connect(self.skipTurn)  # Documentation: self.startButton.clicked.connect(self.startGame)
        self.skipButton.setEnabled(False)
        self.sideDock.addWidget(self.skipButton)

        # Add correct guess button
        self.correctButton = QPushButton("Correct Guess")
        self.correctButton.clicked.connect(self.correctGuess)  # Documentation: self.startButton.clicked.connect(self.startGame)
        self.correctButton.setEnabled(False)
        self.sideDock.addWidget(self.correctButton)

        # Add End Game button
        self.endButton = QPushButton("End Game")
        self.endButton.clicked.connect(self.endGame) # Documentation: self.startButton.clicked.connect(self.startGame)
        # Enable buttons when starting the game
        self.endButton.setEnabled(False)
        self.sideDock.addWidget(self.endButton)

        # start Game shortcut
        startAction= QAction("Start Game", self)
        startAction.setShortcut("Ctrl+G")
        startAction.triggered.connect(self.startGame)
        self.addAction(startAction)
        # skip turn shortcut
        skipAction = QAction("Skip Game", self)
        skipAction.setShortcut("Ctrl+K")
        skipAction.triggered.connect(self.skipTurn)
        self.addAction(skipAction)


        #Setting colour of dock to gray
        playerInfo.setAutoFillBackground(True)
        p = playerInfo.palette()
        p.setColor(playerInfo.backgroundRole(), Qt.GlobalColor.gray)
        playerInfo.setPalette(p)

        #set widget for dock
        self.dockInfo.setWidget(playerInfo)

        # Add a File menu
        fileMenu = self.menuBar().addMenu("File")
        fileMenu.addAction(openAction)
        fileMenu.addAction(saveAction)
        fileMenu.addAction(clearAction)
        fileMenu.addAction(exitAction)

        #Add a divider line
        self.menuBar().addSeparator()

        # view menu
        viewMenu =self.menuBar().addMenu("View")
        viewMenu.addAction(self.dockInfo.toggleViewAction())

        # Drawing Status menu
        self.drawingStatusAction = QAction("Drawing Status", self)

        # Explanation->    Allow menu options to display a checked state
        self.drawingStatusAction.setCheckable(True)

        viewMenu.addAction(self.drawingStatusAction)

        # Help menu
        self.helpAction = QAction("Help", self)
        self.helpAction.setCheckable(True)
        viewMenu.addAction(self.helpAction)
        self.helpAction.toggled.connect(self.toggleHelpWindow)

        # Make the 'View' menu actually open the 'DrawingStatus' window
        self.drawingStatusWindow = DrawingStatusWindow()
        self.drawingStatusAction.triggered.connect(self.toggleDrawingStatus)
        self.drawingStatusWindow.closed.connect(
            lambda: self.drawingStatusAction.setChecked(False)
        )
        self.drawingStatusAction.setChecked(True)
        self.drawingStatusWindow.show()
        # Help window
        self.helpWindow = HelpWindow()
        self.helpWindow.closed.connect(
            lambda: self.helpAction.setChecked(False)
        )

        self.helpAction.setChecked(True)
        self.helpWindow.show()

        #Add a divider line
        self.menuBar().addSeparator()

        self.currentMode = "Easy"

        # Create a menu and two menu items
        # Difficulty menu
        difficultyMenu = self.menuBar().addMenu("Difficulty")

        easyAction = QAction("Easy Mode", self)
        hardAction = QAction("Hard Mode", self)

        difficultyMenu.addAction(easyAction)
        difficultyMenu.addAction(hardAction)

        # Connect two menu items
        easyAction.triggered.connect(lambda: self.changeDifficulty("Easy"))
        hardAction.triggered.connect(lambda: self.changeDifficulty("Hard"))

        self.getList("easy")
        # Game setting
        self.gameStart = False
        self.currentPlayer = 1
        self.currentWord =None

        # Player scores
        self.player1 = 0
        self.player2 = 0

    def toggleDrawingStatus(self, checked):
        if checked:
            self.drawingStatusWindow.show()
        else:
            self.drawingStatusWindow.hide()

    def toggleHelpWindow(self, checked):
        if checked:
            self.helpWindow.show()
        else:
            self.helpWindow.hide()

    # start the game
    def startGame(self):
        if self.gameStart:
            return
        self.gameStart = True
        self.currentPlayer = 1
        # Get a random word
        self.currentWord = self.getWord()

        # Update current turn
        self.turnLabel.setText("Current Drawer: Player 1 \nCurrent Guesser: Player 2")
        self.drawingStatusWindow.updateStatus("Game Started","Player 1")

        # Show the word to the current player
        QMessageBox.information(
            self,
            "Your Word",
            "Player 1, your word is: " + self.currentWord
    )

        self.startButton.setText("Game Started")
        self.startButton.setEnabled(False)
        self.skipButton.setEnabled(True)

        # Enable buttons when starting the game
        self.correctButton.setEnabled(True)
        self.endButton.setEnabled(True)

    # skip the current turn
    def skipTurn(self):
        if not self.gameStart:
            return
        # Change current player
        # Explanation->    Use if-else to implement alternating switching between two players.
        if self.currentPlayer == 1:
            self.currentPlayer = 2
        else:
            self.currentPlayer = 1

        # Get a new random word
        self.currentWord = self.getWord()

        # Update current turn
        self.turnLabel.setText(
            "Current Drawer: Player " + str(self.currentPlayer)
            + "\nCurrent Guesser: Player " + str(3 - self.currentPlayer)
        )

        self.drawingStatusWindow.updateStatus(
            "Game Started",
            "Player" + str(self.currentPlayer)
        )

        # Show the new word
        QMessageBox.information(
            self,
            "Your Word",
            "Player " + str(self.currentPlayer) + ", your word is: " + self.currentWord
)

        # correct guess method
    def correctGuess(self):
        if not self.gameStart:
            return
        # Award points when the word is guessed correctly
        if self.currentPlayer == 1:
            self.player1 = self.player1 +2
            self.player2 = self.player2 +1
        else:
            self.player2 = self.player2 +2
            self.player1 = self.player1 + 1

        # Update scores immediately
        self.player1Label.setText("Player1:" + str(self.player1))
        self.player2Label.setText("Player2:" + str(self.player2))

        # Change to the next player
        if self.currentPlayer ==1:
            self.currentPlayer=2
        else:
            self.currentPlayer=1
        # Get a new word
        self.currentWord = self.getWord()

        # Update current turn information
        self.turnLabel.setText("Current Drawer: Player " + str(self.currentPlayer)
                               + "\nCurrent Guesser: Player " + str(3 - self.currentPlayer)
                               )
        self.drawingStatusWindow.updateStatus(
            "Game Started", "Player" + str(self.currentPlayer)
        )

        # Show the new word to the next drawer
        QMessageBox.information(
            self,
            "Correct Guess!",
            "The word was guessed correctly!\n"
            "Player 1 Score: " + str(self.player1) + "\n"
                                                     "Player 2 Score: " + str(self.player2) + "\n\n"
                                                    "Next Drawer: Player " + str(self.currentPlayer) + "\n"
                                                    "Next Guesser: Player " + str(3 - self.currentPlayer) + "\nYour new word is:\n" + self.currentWord
        )

    # End the game (method)
    def endGame(self):

        # Check if a game is in progress
        if not self.gameStart:
            return

        # Stop the game and disable the buttons (the state when the program is first opened)
        self.gameStart = False
        self.skipButton.setEnabled(False)
        self.correctButton.setEnabled(False)
        self.endButton.setEnabled(False)

        # Determine the winning player
        #Logic:
        #If Player 1 has a higher score, Player 1 wins.
        #If Player 2 has a higher score, Player 2 wins.
        #If both players have the same score, the game ends in a draw.

        if self.player1 > self.player2:
            winner = "Player 1 Wins!"
        elif self.player2 > self.player1:
            winner = "Player 2 Wins!"
        else:
            winner = "It's a Draw!"

        # Display game results
        QMessageBox.information(
            self,
            "Game Over",
            winner + "\n\n"
            + "Player 1 Score: " + str(self.player1) + "\n"
            + "Player 2 Score: " + str(self.player2)
        )

        # Restore the "Start Game" button
        self.startButton.setEnabled(True)
        self.startButton.setText("Start Game")

        # Reset scores for the next game
        self.player1 = 0
        self.player2 = 0

        self.player1Label.setText("Player 1: 0")
        self.player2Label.setText("Player 2: 0")

        # Reset the current player and turn display
        self.currentPlayer = 1
        self.turnLabel.setText("Game not started")

        # Update the Drawing Status window
        self.drawingStatusWindow.updateStatus("Game Ended","None")


    # Automatically close the sub-windows when the main window is closed
    def closeEvent(self, event):
        self.drawingStatusWindow.close()
        self.helpWindow.close()
        event.accept()


    # event handlers
    def mousePressEvent(self, event):  # when the mouse is pressed, documentation: https://doc.qt.io/qt-6/qwidget.html#mousePressEvent
        if event.button() == Qt.MouseButton.LeftButton:  # if the pressed button is the left button
            self.drawing = True  # enter drawing mode
            self.lastPoint = event.pos()  # save the location of the mouse press as the lastPoint
            print(self.lastPoint)  # print the lastPoint for debugging purposes


    def mouseMoveEvent(self, event):  # when the mouse is moved, documenation: documentation: https://doc.qt.io/qt-6/qwidget.html#mouseMoveEvent
        if self.drawing:
            painter = QPainter(self.image)  # object which allows drawing to take place on an image # Documentation: https://doc.qt.io/qt-6/qpainter.html
            # allows the selection of brush colour, brish size, line type, cap type, join type. Images available here http://doc.qt.io/qt-6/qpen.html
            painter.setPen(QPen(self.brushColor, self.brushSize, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.drawLine(self.lastPoint, event.pos())  # draw a line from the point of the orginal press to the point to where the mouse was dragged to
            self.lastPoint = event.pos()  # set the last point to refer to the point we have just moved to, this helps when drawing the next line segment
            self.update()  # call the update method of the widget which calls the paintEvent of this class

    def mouseReleaseEvent(self, event):  # when the mouse is released, documentation: https://doc.qt.io/qt-6/qwidget.html#mouseReleaseEvent
        if event.button() == Qt.MouseButton.LeftButton:  # if the released button is the left button, documentation: https://doc.qt.io/qt-6/qt.html#MouseButton-enum ,
            self.drawing = False  # exit drawing mode

    # paint events
    def paintEvent(self, event): #Documentation: https://doc.qt.io/qt-6/qpaintevent.html
        painter = QPainter(self) # Documentation: https://doc.qt.io/qt-6/qpainter.html
        painter.drawPixmap(QPoint(), self.image)


        font = QFont("Arial", 14)
        font.setBold(True)


    # resize event - this function is called
    def resizeEvent(self, event): # Documentation: https://runebook.dev/en/docs/qt/qdialog/resizeEvent
        self.image = self.image.scaled(self.width(), self.height())

        if hasattr(self, "backgroundLabel"):
            self.backgroundLabel.setGeometry(self.playerInfo.rect())

    # slots
    def save(self):
        filePath, _ = QFileDialog.getSaveFileName(self, "Save Image", "",
                                                  "PNG(*.png);;JPG(*.jpg *.jpeg);;All Files (*.*)")
        if filePath == "":  # if the file path is empty
            return  # do nothing and return
        self.image.save(filePath)  # save file image to the file path

    def clear(self):
        self.image.fill(
            Qt.GlobalColor.white)  # fill the image with white, documentation: https://doc.qt.io/qt-6/qimage.html#fill-2
        self.update()  # call the update method of the widget which calls the paintEvent of this class

    def threepx(self):  # the brush size is set to 3
        self.brushSize = 3
        self.brushLabel = "3px"
        starIcon = QIcon(os.path.join(os.path.dirname(__file__), "icons", "star.png"))
        self.threepxAction.setIcon(starIcon)
        self.fivepxAction.setIcon(QIcon())
        self.tenpxAction.setIcon(QIcon())
        self.twentypxAction.setIcon(QIcon())
        self.update()

    def fivepx(self):
        self.brushSize = 5
        self.brushLabel = "5px"
        starIcon = QIcon(os.path.join(os.path.dirname(__file__), "icons", "star.png"))
        self.threepxAction.setIcon(QIcon())
        self.fivepxAction.setIcon(starIcon)
        self.tenpxAction.setIcon(QIcon())
        self.twentypxAction.setIcon(QIcon())
        self.update()

    def tenpx(self):
        self.brushSize = 10
        self.brushLabel = "10px"
        starIcon = QIcon(os.path.join(os.path.dirname(__file__), "icons", "star.png"))
        self.threepxAction.setIcon(QIcon())
        self.fivepxAction.setIcon(QIcon())
        self.tenpxAction.setIcon(starIcon)
        self.twentypxAction.setIcon(QIcon())
        self.update()

    def twentypx(self):
        self.brushSize = 20
        self.brushLabel = "20px"
        starIcon = QIcon(os.path.join(os.path.dirname(__file__), "icons", "star.png"))
        self.threepxAction.setIcon(QIcon())
        self.fivepxAction.setIcon(QIcon())
        self.tenpxAction.setIcon(QIcon())
        self.twentypxAction.setIcon(starIcon)
        self.update()

    def black(self):  # the brush color is set to black
        self.brushColor = Qt.GlobalColor.black

    def chooseColor(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.brushColor = color
            self.colorAction.setText("Color: " + color.name())

    #Get a random word from the list read from file
    def getWord(self):
        randomWord = random.choice(self.wordList)
        print(randomWord)
        return randomWord

    #read word list from file
    def getList(self, mode):
        with open(os.path.join(os.path.dirname(__file__), mode + 'mode.txt'), encoding="utf-8") as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0
            for row in csv_reader:
                #print(row)
                self.wordList = row
                line_count += 1
            #print(f'Processed {line_count} lines.')

    def changeDifficulty(self, mode):
        self.currentMode = mode
        self.getList(mode.lower())
        self.difficultyLabel.setText("Current Difficulty: " + mode)

        #Add a notification message box
        QMessageBox.information(
            self,
            "Difficulty Changed",
            "The difficulty has been changed to " + mode + " Mode."
        )


    # open a file
    def open(self):
        '''
        This is an additional function which is not part of the tutorial. It will allow you to:
         - open a file dialog box,
         - filter the list of files according to file extension
         - set the QImage of your application (self.image) to a scaled version of the file)
         - update the widget
        '''



        filePath, _ = QFileDialog.getOpenFileName(self, "Open Image", "",
                                                  "PNG(*.png);;JPG(*.jpg *.jpeg);;All Files (*.*)")
        if filePath == "":  # if not file is selected exit
            return
        with open(filePath, 'rb') as f:  # open the file in binary mode for reading
            content = f.read()  # read the file
        self.image.loadFromData(content)  # load the data into the file
        width = self.width()  # get the width of the current QImage in your application
        height = self.height()  # get the height of the current QImage in your application
        self.image = self.image.scaled(width, height)  # scale the image from file and put it in your QImage
        self.update()  # call the update method of the widget which calls the paintEvent of this class


# This is complete
if __name__ == '__main__':
    app = QApplication(sys.argv)

    # mac only - the OS sets icons to 'hidden' by default otherwise:
    app.setAttribute(Qt.ApplicationAttribute.AA_DontShowIconsInMenus, False)

    window = PictionaryGame()
    window.show()
    sys.exit(app.exec())

