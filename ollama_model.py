from ollama import chat


def ollama_search():
    with open('text.txt') as file:
        text =file.read()

    response = chat( # type:ignore
        model='gemma2:2b',
        messages=[{'role': 'user', 'content':text }],
        stream=False
    )
    a = f"{response.message.content}"
    print(a)


    with open("ollama-response.txt",'w',encoding='utf-8') as file:
        file.write(a)

def ollama_web_search():
    pass

