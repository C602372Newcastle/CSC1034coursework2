class Question:
    #constructor
    def __init__(self, text, options, answers, marks_per_answer, topic, last_attempt):
        self.text = text
        self.options = options
        self.answers = answers
        self.marks_per_answer = marks_per_answer
        self.topic = topic
        self.last_attempt = last_attempt
    def get_text(self):
        return str(self.text)
    def get_options(self):
        #Returns options as string e.g.
        string_options=""
        for key,value in self.options.items():
            string_options+=f"{key}:{value}"
        return string_options

    def get_answers(self):
        pass
    def get_marks_per_answer(self):
        pass
    def get_topic(self):
        pass
    def get_last_attempt(self):
        pass
    def __str__(self):
        pass
    def __repr__(self):
        pass
    def __eq__(self, other):
        pass
    def __hash__(self):
        pass
    def get_total_marks(self):
        pass

