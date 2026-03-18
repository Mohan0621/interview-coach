from langchain_community.memory import ConversationBufferMemory
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
def create_conversation_memory():
    return ConversationBufferMemory(
        memory_key="history",
        return_messages=True,
        chat_memory=InMemoryChatMessageHistory()
    )
from typing import List,Set

class InterviewMemory:
    def __init__(self):
        self.chat_memory = InMemoryChatMessageHistory()
        self.topics_covered: Set[str] = set()
        self.questions:int =0
        self.scores:List[int]=[]
    
    def add_exchange(self,question:str,answer:str,topics:List[str], score:int =None):
        self.chat_memory.add_message(HumanMessage(content=answer))
        self.chat_memory.add_message(AIMessage(content=question))
        self.topics_covered.update(topics)
        self.questions +=1
        if score is not None:
            self.scores.append(score)
    
    def get_context(self):
        return {
            "history": self.chat_memory.messages,
            "topics_covered": list(self.topics_covered),
            "questions_asked": self.questions,
            "average_score": sum(self.scores)/len(self.scores) if self.scores else None
        }
    
    def should_wrap_up(self, max_questions=10, topic_threshold=5):
        if self.questions >= max_questions:
            return True
        if len(self.topics_covered) >= topic_threshold:
            return True
        return False
    
