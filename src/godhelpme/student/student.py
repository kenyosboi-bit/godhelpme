from dataclasses import dataclass
from datetime import date


@dataclass
class Student:
	student_id: int
	name: str
	email: str
	dob: date
	credits: int
	enrollment_date: date
	status: str  # using str instead of an enum; comply with database
	archived: bool
	grade: int  # like grade 1-12; not the assessment grades
