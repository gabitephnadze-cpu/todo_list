import streamlit as st
import functions

todos = functions.get_todos()

st.title('My ToDo App')
st.subheader('These are my tasks')

# Show existing tools
for index, todo in enumerate(todos):
    stripped_todo = todo.strip()
    checkbox = st.checkbox(stripped_todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        st.rerun()

with st.form('add_todo_form', clear_on_submit=True):
    new_todo = st.text_input('add new Todo')
    submitted = st.form_submit_button('Add')
    if submitted:
        todo = new_todo.strip()
        if todos and (todo + '\n') not in todos:
            todos.append(todo + '\n')
            functions.write_todos(todos)
            st.rerun()