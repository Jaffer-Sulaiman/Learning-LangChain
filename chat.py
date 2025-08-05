from langchain_core.messages import HumanMessage
from main import config, app
import traceback

while True:
    try:
        query = input("You: ")
        input_messages = [HumanMessage(query)]
        output = app.invoke({"messages": input_messages}, config)
        output["messages"][-1].pretty_print()
        
        #print(output)
        #for msg in output['messages']:
            #rint(msg.content)

        if 'bye' in query:
            break
    
    except Exception as e:
        print({'error': f'{e}'})
        traceback.print_exc()