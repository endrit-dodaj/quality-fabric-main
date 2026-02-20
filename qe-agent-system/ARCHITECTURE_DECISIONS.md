If we put the BA logic inside state.py, that file would eventually become 2,000 lines long and very hard to manage. By keeping it separate:

state.py stays clean: It only tells us what data is being passed around.

graph.py stays focused: It only tells us how the agents are working and talking.