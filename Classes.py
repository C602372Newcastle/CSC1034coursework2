import csv
import json


class Question:
    #constructor
    def __init__(self, text, options, answers, marks_per_answer, topic, last_attempt):
        if len(answers) <1: raise ValueError("Answer list must have at least one element")
        for answer in answers:
            if answer not in options: raise ValueError("Answer must be an option")
        if marks_per_answer < 1: raise ValueError("Marks per answer must be positive")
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


class QuestionManager:
    def __init__(self, questions=None):
        if questions is not None:
            self.questions = questions
        else:   self.questions = []

    def get_questions(self,):
        return self.questions

    def __str__(self):
        return f"{self.questions}"

    def __repr__(self):
        return f"questions={self.questions}"

    def add_question(self, question):
        temptotal=0
        for mquestion in self.questions:
            if question.get_topic() == mquestion.get_topic():
                temptotal+=1
        if temptotal>=20: raise RuntimeError(f"This topic has the max number of questions")
        else:
            if question not in self.get_questions():
                self.questions.append(question)

    def remove_question(self, question):
        if question in self.questions:
            self.questions.remove(question)

    def edit_question(self, old_question, new_question):
        self.questions.remove(old_question)
        try:    self.questions.append(new_question)
        except: self.questions.append(old_question)
        #new question must pass new_question requirements, otherwise the removed question is readded

    def search_by_text(self, text):
        return_questions=[]
        for question in self.questions:
            if text.lower() in question.get_text().lower():
                return_questions.append(question)
        return return_questions

    def search_by_total_marks(self, total_marks):
        return_questions=[]
        for question in self.questions:
            if question.get_total_marks() == total_marks:
                return_questions.append(question)
        return return_questions

    def get_questions_by_topic_and_last_attempt(self, topic, last_attempt):
        return_questions=[]
        for question in self.questions:
            if topic == question.get_topic() and last_attempt == question.get_last_attempt():
                return_questions.append(question)
        return return_questions

    def get_category_count_per_topic(self):
        topic_count_dict={}
        for question in self.questions:
            if question.get_topic() in topic_count_dict:
                topic_count_dict[question.get_topic()] += 1
            else:
                topic_count_dict[question.get_topic()]=1
        return topic_count_dict


    def get_total_marks_per_topic(self, topics):
        topic_mark_count_dict={}
        for question in self.questions:
            if question.get_topic() in topic_mark_count_dict:
                topic_mark_count_dict[question.get_topic()] += question.get_total_marks()
            else:
                if question.get_topic() in topics:
                    topic_mark_count_dict[question.get_topic()]=question.get_total_marks()
        return topic_mark_count_dict

    def get_last_attempt_count_per_topic(self):
        topic_count_dict={}
        for question in self.questions:
            if question.get_topic() not in topic_count_dict:
                topic_count_dict[question.get_topic()]={True:0, False:0}

        for topic, value in topic_count_dict.items():
            for question in self.questions:
                if topic == question.get_topic():
                    value[question.get_last_attempt()] += 1
        return topic_count_dict


    def load_from_file(self, file_name):
        with open(file_name, "r",newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                options=json.loads(row["options"])
                answers=set(json.loads(row["answers"]))
                marks_per_answer=int(json.loads(row["marks_per_answer"]))
                new_question = Question(text=row["text"],options=options,answers=answers,marks_per_answer=marks_per_answer,topic=row["topic"],last_attempt=row["last_attempt"])
                self.add_question(new_question)

    def save_to_file(self, file_name):
        with open(file_name, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["text", "options", "answers", "marks_per_answer","topic", "last_attempt"])
            writer.writeheader()
            for question in self.questions:
                writer.writerow({
                    "text":question.get_text(),
                    "options": json.dumps(question.get_options()),
                    "answers": json.dumps(list(question.get_answers())),
                    "marks_per_answer": question.get_marks_per_answer(),
                    "topic": question.get_topic(),
                    "last_attempt": question.get_last_attempt()
                })


q1=Question("goobo",{"a":"bdsofi","b":"bigger"},{"b"},1,"maths",False)
q2=Question("goawdasobo",{"a":"bdswadofi","b":"rudolph"},{"a"},2,"french",True)

qmnger1= QuestionManager()
#print(qmnger1.get_total_marks_per_topic(["french","maths"]))
print(qmnger1.get_questions())
qmnger1.load_from_file("test.csv")
print(qmnger1.get_questions())