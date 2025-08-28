from flask import Flask
import pygetwindow as gw
import pyautogui

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome Page"

@app.route('/close_chrome')
def close_chrome():
    try:
        # Find all Chrome windows
        chrome_windows = [w for w in gw.getWindowsWithTitle('Chrome') if w.isVisible]

        if chrome_windows:
            # Close the last opened Chrome window
            last_window = chrome_windows[-1]
            last_window.close()

            # Minimize remaining Chrome windows
            for win in chrome_windows[:-1]:
                if win.isMinimized is False:
                    win.minimize()

            return "Closed last Chrome window & minimized others."
        else:
            return "No Chrome window found."

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    app.run()
