from app import db


class Task(db.Model):
    __tablename__ = 'tasks'

    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String, nullable=False)
    done = db.Column(db.Boolean, default=False, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)

    def __repr__(self):
        return f"<TASK {self.text}, Done: {self.done}>"

    def get_id(self):
        return self.id

    def to_dict(self):
        return {'id': self.id,
                'text': self.text,
                'done': self.done}

