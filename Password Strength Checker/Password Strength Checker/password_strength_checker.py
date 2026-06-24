import re  # Imports the regular expression library so we can search for password patterns.
import customtkinter as ctk  


ctk.set_appearance_mode("light")  # Sets the whole app to light mode for a clean professional look.
ctk.set_default_color_theme("blue")  # Sets the default color theme used by CustomTkinter widgets.


def check_password_rules(password):  # Defines a function that checks every password rule.
    """Return a dictionary with True or False for each password requirement."""  # Explains what this function returns.
    return {  # Starts a dictionary that stores the result of each rule.
        "At least 8 characters": len(password) >= 8,  # Checks whether the password has 8 or more characters.
        "At least one uppercase letter": bool(re.search(r"[A-Z]", password)),  # Checks for any capital letter from A to Z.
        "At least one lowercase letter": bool(re.search(r"[a-z]", password)),  # Checks for any small letter from a to z.
        "At least one number": bool(re.search(r"[0-9]", password)),  # Checks for any digit from 0 to 9.
        "At least one special symbol": bool(re.search(r"[^A-Za-z0-9]", password)),  # Checks for any non-letter and non-number symbol.
    }  # Ends the dictionary.


def calculate_strength(rule_results):  # Defines a function that calculates the score and strength label.
    """Calculate the score out of 100 and return the strength text."""  # Explains what this function gives back.
    passed_checks = sum(rule_results.values())  # Counts how many password rules were passed.
    total_checks = len(rule_results)  # Counts how many password rules exist in total.
    score = int((passed_checks / total_checks) * 100)  # Converts passed checks into a percentage score.

    if score <= 40:  # Starts the weak condition when the score is 40 or below.
        strength = "Weak"  # Stores the strength label as Weak.
        color = "#dc2626"  # Stores a red color for weak passwords.
    elif score <= 80:  # Starts the medium condition when the score is between 60 and 80.
        strength = "Medium"  # Stores the strength label as Medium.
        color = "#d97706"  # Stores an amber color for medium passwords.
    else:  # Runs when the score is above 80.
        strength = "Strong"  # Stores the strength label as Strong.
        color = "#16a34a"  # Stores a green color for strong passwords.

    return score, strength, color  # Sends the score, strength text, and display color back to the caller.


class PasswordStrengthApp(ctk.CTk):  # Creates the main application window by extending CustomTkinter's CTk class.
    def __init__(self):  # Defines the setup method that runs when the app starts.
        super().__init__()  # Runs the setup code from the parent CTk window class.

        self.title("Password Strength Checker")  # Sets the title shown at the top of the app window.
        self.geometry("760x620")  # Sets the starting size of the window.
        self.minsize(680, 560)  # Sets the smallest allowed window size.
        self.configure(fg_color="#f3f6fb")  # Sets the main background color of the app.

        self.grid_columnconfigure(0, weight=1)  # Allows the main column to stretch when the window is resized.
        self.grid_rowconfigure(0, weight=1)  # Allows the main row to stretch when the window is resized.

        self.main_frame = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=8)  # Creates a white panel for all content.
        self.main_frame.grid(row=0, column=0, padx=32, pady=32, sticky="nsew")  # Places the panel with padding around it.
        self.main_frame.grid_columnconfigure(0, weight=1)  # Allows the frame content to stretch horizontally.

        self.title_label = ctk.CTkLabel(  # Creates the main heading label.
            self.main_frame,  # Puts the label inside the main frame.
            text="Password Strength Checker",  # Sets the heading text.
            font=ctk.CTkFont(size=30, weight="bold"),  # Sets a large bold font for the heading.
            text_color="#111827",  # Sets the heading text color.
        )  # Ends the heading label setup.
        self.title_label.grid(row=0, column=0, padx=28, pady=(30, 8), sticky="w")  # Places the heading at the top.

        self.subtitle_label = ctk.CTkLabel(  # Creates a short description label.
            self.main_frame,  # Puts the description inside the main frame.
            text="Enter a password to see detailed checks, strength level, and security score.",  # Sets helpful description text.
            font=ctk.CTkFont(size=15),  # Sets a readable font size.
            text_color="#4b5563",  # Sets a softer gray color for supporting text.
        )  # Ends the description label setup.
        self.subtitle_label.grid(row=1, column=0, padx=28, pady=(0, 24), sticky="w")  # Places the description under the heading.

        self.input_label = ctk.CTkLabel(  # Creates a label for the password input box.
            self.main_frame,  # Puts the label inside the main frame.
            text="Password",  # Sets the label text.
            font=ctk.CTkFont(size=14, weight="bold"),  # Sets a small bold font.
            text_color="#1f2937",  # Sets a dark text color.
        )  # Ends the input label setup.
        self.input_label.grid(row=2, column=0, padx=28, pady=(0, 8), sticky="w")  # Places the label above the input box.

        self.password_entry = ctk.CTkEntry(  # Creates the password input field.
            self.main_frame,  # Puts the input field inside the main frame.
            height=46,  # Sets the height of the input field.
            font=ctk.CTkFont(size=16),  # Sets the input text size.
            placeholder_text="Type your password here",  # Shows hint text before the user types.
            show="*",  # Hides typed characters by showing stars.
            border_color="#cbd5e1",  # Sets a soft border color.
        )  # Ends the input field setup.
        self.password_entry.grid(row=3, column=0, padx=28, pady=(0, 18), sticky="ew")  # Places the input field.

        self.button_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")  # Creates a transparent frame for buttons.
        self.button_frame.grid(row=4, column=0, padx=28, pady=(0, 26), sticky="ew")  # Places the button frame below the input.
        self.button_frame.grid_columnconfigure(0, weight=1)  # Allows the first button column to stretch.
        self.button_frame.grid_columnconfigure(1, weight=1)  # Allows the second button column to stretch.

        self.check_button = ctk.CTkButton(  # Creates the Check Password button.
            self.button_frame,  # Puts the button inside the button frame.
            text="Check Password",  # Sets the button text.
            height=44,  # Sets the button height.
            font=ctk.CTkFont(size=15, weight="bold"),  # Sets the button font.
            fg_color="#2563eb",  # Sets a professional blue button color.
            hover_color="#1d4ed8",  # Sets a darker blue when the mouse hovers.
            command=self.check_password,  # Runs the check_password method when clicked.
        )  # Ends the Check Password button setup.
        self.check_button.grid(row=0, column=0, padx=(0, 10), sticky="ew")  # Places the Check Password button.

        self.reset_button = ctk.CTkButton(  # Creates the Reset button.
            self.button_frame,  # Puts the button inside the button frame.
            text="Reset",  # Sets the button text.
            height=44,  # Sets the button height.
            font=ctk.CTkFont(size=15, weight="bold"),  # Sets the button font.
            fg_color="#64748b",  # Sets a neutral slate button color.
            hover_color="#475569",  # Sets a darker slate color when hovered.
            command=self.reset_app,  # Runs the reset_app method when clicked.
        )  # Ends the Reset button setup.
        self.reset_button.grid(row=0, column=1, padx=(10, 0), sticky="ew")  # Places the Reset button.

        self.score_frame = ctk.CTkFrame(self.main_frame, fg_color="#eff6ff", corner_radius=8)  # Creates a highlighted score area.
        self.score_frame.grid(row=5, column=0, padx=28, pady=(0, 24), sticky="ew")  # Places the score area.
        self.score_frame.grid_columnconfigure(0, weight=1)  # Allows score content to stretch.

        self.strength_label = ctk.CTkLabel(  # Creates the strength result label.
            self.score_frame,  # Puts the label inside the score area.
            text="Strength: Not checked",  # Sets the default strength text.
            font=ctk.CTkFont(size=22, weight="bold"),  # Sets a large bold font for the result.
            text_color="#334155",  # Sets a neutral text color before checking.
        )  # Ends the strength label setup.
        self.strength_label.grid(row=0, column=0, padx=22, pady=(20, 6), sticky="w")  # Places the strength label.

        self.score_label = ctk.CTkLabel(  # Creates the security score label.
            self.score_frame,  # Puts the label inside the score area.
            text="Security Score: 0 / 100",  # Sets the default score text.
            font=ctk.CTkFont(size=16, weight="bold"),  # Sets a clear font for the score.
            text_color="#334155",  # Sets a neutral score color.
        )  # Ends the score label setup.
        self.score_label.grid(row=1, column=0, padx=22, pady=(0, 18), sticky="w")  # Places the score label.

        self.results_title = ctk.CTkLabel(  # Creates the title above the detailed results.
            self.main_frame,  # Puts the title inside the main frame.
            text="Detailed Checks",  # Sets the title text.
            font=ctk.CTkFont(size=18, weight="bold"),  # Sets the title font.
            text_color="#111827",  # Sets the title color.
        )  # Ends the results title setup.
        self.results_title.grid(row=6, column=0, padx=28, pady=(0, 12), sticky="w")  # Places the detailed checks title.

        self.results_frame = ctk.CTkFrame(self.main_frame, fg_color="#f8fafc", corner_radius=8)  # Creates a frame for rule results.
        self.results_frame.grid(row=7, column=0, padx=28, pady=(0, 28), sticky="ew")  # Places the rule results frame.
        self.results_frame.grid_columnconfigure(0, weight=1)  # Allows result labels to stretch.

        self.result_labels = {}  # Creates an empty dictionary to store labels for each rule.
        rule_names = [  # Starts a list of all password rules shown in the GUI.
            "At least 8 characters",  # Adds the length rule.
            "At least one uppercase letter",  # Adds the uppercase rule.
            "At least one lowercase letter",  # Adds the lowercase rule.
            "At least one number",  # Adds the number rule.
            "At least one special symbol",  # Adds the special symbol rule.
        ]  # Ends the rule list.

        for row_number, rule_name in enumerate(rule_names):  # Loops through each rule with its row number.
            label = ctk.CTkLabel(  # Creates one label for the current rule.
                self.results_frame,  # Puts the label inside the results frame.
                text=f"Pending - {rule_name}",  # Shows pending text before checking.
                font=ctk.CTkFont(size=15),  # Sets the rule label font.
                text_color="#475569",  # Sets a calm gray color for pending results.
                anchor="w",  # Aligns label text to the left.
            )  # Ends the rule label setup.
            label.grid(row=row_number, column=0, padx=20, pady=8, sticky="ew")  # Places the rule label in the results frame.
            self.result_labels[rule_name] = label  # Saves the label so we can update it later.

        self.password_entry.bind("<Return>", lambda event: self.check_password())  # Lets the Enter key check the password.

    def check_password(self):  # Defines the method that runs when the Check Password button is clicked.
        password = self.password_entry.get()  # Gets the password text typed by the user.
        rule_results = check_password_rules(password)  # Checks the password against all rules.
        score, strength, color = calculate_strength(rule_results)  # Calculates the score, strength label, and color.

        self.strength_label.configure(text=f"Strength: {strength}", text_color=color)  # Updates the strength label in the GUI.
        self.score_label.configure(text=f"Security Score: {score} / 100", text_color=color)  # Updates the score label in the GUI.

        for rule_name, passed in rule_results.items():  # Loops through every rule and whether it passed.
            if passed:  # Checks if the current rule passed.
                result_text = f"Passed - {rule_name}"  # Creates success text for the rule.
                result_color = "#16a34a"  # Uses green for a passed rule.
            else:  # Runs when the current rule failed.
                result_text = f"Failed - {rule_name}"  # Creates failure text for the rule.
                result_color = "#dc2626"  # Uses red for a failed rule.

            self.result_labels[rule_name].configure(text=result_text, text_color=result_color)  # Updates the matching rule label.

    def reset_app(self):  # Defines the method that clears the app.
        self.password_entry.delete(0, "end")  # Removes all text from the password input field.
        self.strength_label.configure(text="Strength: Not checked", text_color="#334155")  # Resets the strength label.
        self.score_label.configure(text="Security Score: 0 / 100", text_color="#334155")  # Resets the score label.

        for rule_name, label in self.result_labels.items():  # Loops through every detailed result label.
            label.configure(text=f"Pending - {rule_name}", text_color="#475569")  # Resets each rule back to pending.

        self.password_entry.focus()  # Places the typing cursor back inside the password input.


if __name__ == "__main__":  # Checks that this file is being run directly.
    app = PasswordStrengthApp()  # Creates the app window from the PasswordStrengthApp class.
    app.mainloop()  # Starts the GUI event loop so the window stays open and responds to clicks.
