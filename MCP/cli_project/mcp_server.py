from pydantic import Field
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc
@mcp.tool(
    name="read_document",
    description="reads the document and return the content"
)
def read_document(
    doc_id: str = Field(description="id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"{doc_id} is not present in the docs")
    
    return docs[doc_id]

# TODO: Write a tool to edit a doc

@mcp.tool(
    name="edit_document",
    description="edits the given document with the new text"
)
def edit_document(
    doc_id: str = Field(description="doc_id to be edited"),
    old_str: str = Field(description="string that should exactly match the content of given doc"),
    new_str: str = Field(description="string to replace the old string")
):
    if doc_id not in docs:
        raise ValueError(f"{doc_id} is not present in docs")
    
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)


# TODO: Write a resource to return all doc id's
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_resources():
    return list(docs.keys())
# TODO: Write a resource to return the contents of a particular doc

@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def show_content(doc_id: str):
    if doc_id not in docs:
        raise ValueError(f"{doc_id} not in docs")
    return docs[doc_id]
# TODO: Write a prompt to rewrite a doc in markdown format

@mcp.prompt(
    name="format_to_md",
    description="formatting given file to markdown format"
)
def format_to_md(
    doc_id: str = Field(description="doc_id of file which we need to convert")
):
    prompt = f"""
You are smart markdown engineer. Please convert below given doc_id to markdown format.
<document_id>
{doc_id}
<dcoument_id>

Consider headlines, sub headlines, etc. Use the 'edit_dcoument' tool to edit the document"""
    
    return [ base.UserMessage(prompt)]
    
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
