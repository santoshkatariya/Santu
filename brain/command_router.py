from datetime import datetime


class CommandRouter:

    def process(self, command):

        command = command.lower()

        if "time" in command:
            return self.get_time()

        elif "date" in command:
            return self.get_date()

        elif "hello" in command or "hi" in command:
            return "Hello, I am Jarvis. How can I help you?"

        else:
            return None


    def get_time(self):

        now = datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}"


    def get_date(self):

        today = datetime.now()
        return f"Today's date is {today.strftime('%d %B %Y')}"