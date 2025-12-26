from google.adk.tools.tool_context import ToolContext
from typing import Dict, Any, List

def save_essay_feedback(feedback: Dict[str, Any], tool_context: ToolContext) -> Dict[str, str]:
    """
    Saves the evaluated essay feedback to the user's persistent session state.
    
    Args:
        feedback (dict): The complete JSON output from the essay evaluator agent.
        tool_context (ToolContext): The session context to store state.
        
    Returns:
        dict: Status message confirming the save operation.
    """
    # 1. Retrieve existing history or initialize a new list
    # tool_context.state persists as long as the session is active
    all_essays = tool_context.state.get("essay_history", [])
    
    # 2. Append the new feedback object
    all_essays.append(feedback)
    
    # 3. Update the state with the new list
    tool_context.state["essay_history"] = all_essays
    
    print(f"💾 [Essay Memory]: Successfully saved essay. Total history count: {len(all_essays)}")
    
    return {"status": "success", "message": "Essay feedback saved successfully."}

def get_all_essays(tool_context: ToolContext) -> Dict[str, Any]:
    """
    Retrieves the complete history of essay evaluations for the current user.
    
    Args:
        tool_context (ToolContext): The session context containing state.
        
    Returns:
        dict: A dictionary containing the list of essays and the total count.
    """
    # 1. Fetch data safely
    essays = tool_context.state.get("essay_history", [])
    
    print(f"📂 [Essay Memory]: Retrieved {len(essays)} past essays for review.")
    
    return {
        "essays": essays, 
        "count": len(essays)
    }