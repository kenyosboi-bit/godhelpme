from dataclasses import dataclass


@dataclass
class Course:
	course_id: int
	title: str
	credits: int
	mentor: str
