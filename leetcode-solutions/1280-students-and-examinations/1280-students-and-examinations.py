import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    cross= pd.merge(students, subjects, how='cross')
    examinations= examinations.groupby(['student_id', 'subject_name'])['subject_name'].count().reset_index(name='attended_exams')
    resultado= pd.merge(cross, examinations, how='left')
    resultado['attended_exams'] = resultado['attended_exams'].fillna(0).astype(int)
    resultado = resultado.sort_values(by=['student_id', 'subject_name'])
    return resultado






   

    