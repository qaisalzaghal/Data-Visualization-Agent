import matplotlib
matplotlib.use('Agg') 

import matplotlib.pyplot as plt
import os
import pandas as pd
from langchain_openai import ChatOpenAI
from langchain_experimental.agents import create_pandas_dataframe_agent
import uuid
from dotenv import load_dotenv

load_dotenv()

class DataAgent:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        self.api_key = os.getenv("OPENAI_API_KEY")

        if not self.api_key:
            raise ValueError("API Key not found! Please set OPENAI_API_KEY in .env file.")
        
        self.df = pd.read_csv(csv_path)
        
        self.llm = ChatOpenAI(
            model="gpt-4o",
            temperature=0,
            api_key=self.api_key
        )

    def ask(self, query: str):

        filename = f"plot_{uuid.uuid4().hex}.png"
        
        
        save_dir = os.path.join(os.getcwd(), "static", "images")
        os.makedirs(save_dir, exist_ok=True)
        full_path = os.path.join(save_dir, filename)
        
        full_path = full_path.replace("\\", "/")

        
        prefix_instruction = f"""
        You are a generic python coding agent working with a pandas dataframe `df`.
        
        RULES FOR PLOTTING (FOLLOW STRICTLY):
        1. When asked to plot, create the chart using matplotlib or seaborn.
        2. DO NOT use `plt.show()`. Using it will cause an error.
        3. Instead of showing the plot, YOU MUST save it to this exact path:
           `{full_path}`
           
           Use this code block to save:
           ```python
           plt.savefig('{full_path}', bbox_inches='tight')
           plt.close() # Close to free memory
           ```
        4. If the plot is saved successfully, your final response MUST be just the filename: "{filename}"
        5. Do not write any other text in the final answer if a plot is requested.
        """

        agent = create_pandas_dataframe_agent(
            self.llm,
            self.df,
            verbose=True,
            agent_type="openai-functions",
            allow_dangerous_code=True,
            agent_executor_kwargs={"handle_parsing_errors": True},
            prefix=prefix_instruction
        )

        try:
            response = agent.invoke(query)
            output_text = str(response['output']).strip()

           
            if os.path.exists(full_path):
                return {
                    "type": "image",
                    "answer": "Here is the chart:",
                    "image_url": f"/static/images/{filename}" 
                }
            
            return {
                "type": "text",
                "answer": output_text
            }

        except Exception as e:
            return {"type": "error", "message": str(e)}