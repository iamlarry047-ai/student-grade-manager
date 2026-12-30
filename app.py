import re
import statistics
import streamlit as st

def calculate_average(scores):
    return sum(scores) / len(scores)

def get_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

def validate_student(student_id, name, scores):
    if not re.fullmatch(r'S\d{3}', student_id):
        return f'Invalid student ID: {student_id}'
    if name == '':
        return 'Name cannot be empty.'
    if len(scores) == 0:
        return 'Enter at least one score.'
    return None

if 'students' not in st.session_state:
    st.session_state.students = []

st.title('Student Grade Manager')

with st.form('add_student', clear_on_submit=True):
    student_id = st.text_input('Student ID (e.g. S001)')
    name = st.text_input('Name')
    raw_scores = st.text_input('Scores separated by commas (e.g. 80, 75, 90)')
    submitted = st.form_submit_button('Add student')

if submitted:
    scores = []
    try:
        for item in raw_scores.split(','):
            scores.append(int(item))
    except ValueError:
        st.error('Scores must be whole numbers.')
    else:
        error = validate_student(student_id.strip(), name.strip(), scores)
        if error:
            st.error(error)
        else:
            st.session_state.students.append(
                {'id': student_id.strip(), 'name': name.strip(), 'scores': scores}
            )
            st.success(f'{name.strip()} added.')

students = st.session_state.students

if len(students) > 0:
    rows = []
    grade_counts = {}
    for student in students:
        average = calculate_average(student['scores'])
        grade = get_grade(average)
        rows.append({'Name': student['name'], 'Average': round(average, 1), 'Grade': grade})
        grade_counts[grade] = grade_counts.get(grade, 0) + 1

    display_rows = []
    for row in rows:
        display_rows.append({
            'Name': row['Name'],
            'Average': f"{row['Average']:.2f}",
            'Grade': row['Grade'],
        })
    st.table(display_rows)

    averages = []
    for row in rows:
        averages.append(row['Average'])
    top = rows[0]
    for row in rows:
        if row['Average'] > top['Average']:
            top = row

    st.subheader('Summary')
    st.write('Class average:', round(statistics.mean(averages), 1))
    st.write('Top student:', top['Name'], top['Average'])
    for letter, count in grade_counts.items():
        st.write(f'{letter}: {count}')
else:
    st.info('No students yet. Add one above.')