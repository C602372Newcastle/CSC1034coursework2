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
        #Returns options as dict
        return dict(self.options)
    def get_answers(self):
        return set(self.answers)
    def get_marks_per_answer(self):
        return int(self.marks_per_answer)
    def get_topic(self):
        return str(self.topic)
    def get_last_attempt(self):
        return bool(self.last_attempt)
    def __str__(self):
        return f"{self.text},{str(self.options)},{str(self.answers)},{str(self.marks_per_answer)},{self.topic},{str(self.last_attempt)}"
    def __repr__(self):
        return f"text={self.text}, options={self.options},answers={self.answers}, marks_per_answer={self.marks_per_answer}, topic={self.topic}, last_attempt={self.last_attempt}"
    def __eq__(self, other):
        if hash(self)==hash(other):
            return True
        else: return False
    def __hash__(self):
        return hash(str(self))
    def get_total_marks(self):
        return self.marks_per_answer*len(self.answers)
