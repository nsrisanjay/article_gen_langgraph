from typing import TypedDict,List,Literal,NotRequired,Annotated

class Queries(TypedDict):
    Query_param:str
    sources: List[str]

class Content(TypedDict):
    Source:str
    content:str
    relevancyFlags:bool
    Reason:NotRequired[str]

class ResearcherAgent(TypedDict):
    maxIterations:int
    iterationsWithValidator:int
    queries: List[Queries]
    Content: Annotated[List[Content], operator.add]
    currentStatus: Literal["Running","Done","Waiting"]
    
