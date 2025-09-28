import turtle
import pandas
screen = turtle.Screen()
screen.title('US STATES GAME')
image = 'blank_states_img.gif'
screen.addshape(image)
turtle.shape(image)

states_data = pandas.read_csv("50_states.csv")
state_names = states_data['state'].to_list()
guessed_sates=[]
while len(state_names):
    user_input=turtle.textinput(f"{len(guessed_sates)}/{len(state_names)}","Enter the state: ").title()
    if user_input=='Exit':
        missing_states=[]
        for state in state_names:
            if state not in guessed_sates:
                missing_states.append(state)
        data = pandas.DataFrame(missing_states)
        data.to_csv('missing_states.csv')
        break
    if user_input in state_names:
        guessed_sates.append(user_input)
        points = states_data[states_data.state==user_input]
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(points.x.item(),points.y.item())
        t.write(user_input)

screen.mainloop()
