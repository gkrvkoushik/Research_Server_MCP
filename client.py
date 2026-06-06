import asyncio

from mcp.client.streamable_http import streamable_http_client

from mcp import ClientSession

from llm import llm

import json

async def main():
    async with streamable_http_client(
    "http://localhost:8888/mcp"
    )as(
        read_stream,
        write_stream,
        _
    ):
        async with ClientSession(
            read_stream,
            write_stream
        ) as session:
            await session.initialize()
            tools=await session.list_tools()

            print("Tools :",tools)

            # wiki_result= await session.call_tool(
            #     "wikipedia_search",
            #     {
            #         "query":"Search about Machine Learning"
            #     }
            # )

            # print("Wikipedia Result ",wiki_result)


            # arxiv_result=await session.call_tool(
            #     "arxiv_search",
            #     {
            #         "query":"Tell me about latest RAG research papers"
            #     }
            # )

            # print("Arxiv Result ",arxiv_result)

            tool_definitions=[]

            for tool in tools.tools:
                tool_definitions.append({
                    "tool_name":tool.name,
                    "tool_description":tool.description
                })

            query=input("Ask a question > ")

            tool_selection=llm.models.generate_content(
                model="gemini-3.5-flash",
                contents=f'''
                    Available tools are {tool_definitions}

                    User question
                    {query}

                    Choose the best possible tool and return the response in JSON format 
                    Return only json:
                    {
                        {
                            "tool":"....",
                            "query":"...."
                        }
                    }

                '''
            )

            print("Tool selection is ", tool_selection)
            
            response_text=tool_selection.text
            response_text = response_text.replace("```json", "")
            response_text = response_text.replace("```", "")
            response_text = response_text.strip()

            decision = json.loads(response_text)
            

            tool=decision["tool"]
            user_query=decision["query"]

            tool_result=await session.call_tool(
                tool,
                {
                    "query":user_query
                }

            )
            print(tool_result)

            final_response = llm.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"""
            User Question:
            {user_query}

            Tool Result:
            {tool_result}

            Answer the user's question.
            """
            )

            print(final_response.text)


if __name__=="__main__":
    asyncio.run(main())