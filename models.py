from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# ---------------- MEMBER ----------------
class Member(db.Model):
    __tablename__ = 'members'

    member_id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    age = db.Column(db.Integer, nullable=False)

    # Relationship
    registrations = db.relationship('Registration', backref='member', lazy=True)


# ---------------- CLASS ----------------
class Class(db.Model):
    __tablename__ = 'classes'

    class_id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    # INDEXES (Stage 3 requirement)
    trainer = db.Column(db.String(100), nullable=False, index=True)
    date = db.Column(db.String(20), nullable=False, index=True)

    duration = db.Column(db.Integer, nullable=False)
    capacity = db.Column(db.Integer, nullable=False)

    # Relationship
    registrations = db.relationship('Registration', backref='gym_class', lazy=True)


# ---------------- REGISTRATION ----------------
class Registration(db.Model):
    __tablename__ = 'registrations'

    registration_id = db.Column(db.Integer, primary_key=True)

    # INDEXES ON FOREIGN KEYS
    member_id = db.Column(
        db.Integer,
        db.ForeignKey('members.member_id'),
        nullable=False,
        index=True
    )

    class_id = db.Column(
        db.Integer,
        db.ForeignKey('classes.class_id'),
        nullable=False,
        index=True
    )

    status = db.Column(db.String(50), nullable=False)