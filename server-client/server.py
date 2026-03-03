from  fastmcp import FastMCP
mcp=FastMCP("KOYEL-MCP")
'''
how to test mcp server without using any code 
we use inspector
uv add fastmcp
uv add mcp
npx @modelcontextprotocol/inspector-->GUI

'''

@mcp.tool
def add(a:int, b:int)->int:
     """

     :param a:
     :param b:
     :return:
     """
     return a+b
   

"""
@mcp.tool
def testnum(l:list,num:int)->int:
    
 
    for i in l:
       if i==num:
           return num
"""

'''
stdio--->data can not be transfered in web
streamable-http-->data transfered in web(third party example-->claud,openai,ai)
sse--->SSE most commonly refers to Security Service Edge (cloud security), Senior Section Engineer (Indian Railways recruitment), Social Stock Exchange (financial platform), or Server-Sent Events (web technology).
'''
if __name__=="__main__":
    mcp.run(transport="streamable-http")
