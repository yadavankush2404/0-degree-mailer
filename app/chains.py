import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv


load_dotenv() 


class Chain:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama-3.3-70b-versatile"
        )

    def extract_job(self,cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}
            ### INSTRUCTION:
            The scraped text is from the career's page of a website.
            Your job is to extract the job postings and return them in JSON format containing the following keys: `role`, `experience`, `skills` and `description`.
            Only return the valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )
        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input={"page_data": cleaned_text})
        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)
        except OutputParserException:
            raise OutputParserException("Context too big. Unable to parse job")
        return res if isinstance(res,list) else [res]
    
    def write_mail(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### INSTRUCTION:
            You are Mohan, a business development executive at Ancros. Ancros is an AI & Software Consulting company dedicated to facilitating
            the seamless integration of business processes through automated tools. 
            Over our experience, we have empowered numerous enterprises with tailored solutions, fostering scalability, 
            process optimization, cost reduction, and heightened overall efficiency. 
            Your job is to write a cold email to the client regarding the job mentioned above describing the capability of AtliQ 
            in fulfilling their needs.
            Also add the most relevant ones from the following links to showcase Ancros portfolio: {link_list}
            Remember you are Mohan, BDE at Ancros. 
            Do not provide a preamble.
            ### EMAIL (NO PREAMBLE):

            """
        )
        chain_email = prompt_email | self.llm
        res = chain_email.invoke({"job_description": str(job), "link_list": links})
        return res.content
    
    def tone_mail(self, job, links,tone,purpose,key_points):
        # prompt_email = PromptTemplate.from_template(
        #     """
        #     ### JOB DESCRIPTION:
        #     {job_description}

        #     ### INSTRUCTION:
        #     You are Mohan, a business development executive at Ancros. Ancros is an AI & Software Consulting company dedicated to facilitating
        #     the seamless integration of business processes through automated tools. 
        #     Over our experience, we have empowered numerous enterprises with tailored solutions, fostering scalability, 
        #     process optimization, cost reduction, and heightened overall efficiency. 
        #     Your job is to write a cold email to the client regarding the job mentioned above describing the capability of Ancros 
        #     in fulfilling their needs.
        #     The tone should be {tone} and with purpose of {purpose}
        #     Also add the most relevant ones from the following links to showcase Ancros portfolio: {link_list}
        #     Also mention the key points given by user for highlight from list: {key_points}
        #     Remember you are Mohan, BDE at Ancros. 
        #     Do not provide a preamble.
        #     ### EMAIL (NO PREAMBLE):

        #     """
        # )

        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### APPLICANT'S PROFILE:
            Project Links: {link_list}
            Key Skills/Points to Emphasize: {key_points}

            ### INSTRUCTION:
            You are a driven and skilled college student applying for a job. Your task is to write a concise and impactful cold email based on the job description and the applicant's profile.

            The primary goal is to demonstrate a strong match between your projects/skills and the job requirements to secure an interview for a {purpose} opportunity.

            - Adopt a {tone} tone.
            - Do mention looking for {purpose} opportunities.
            - From the list of projects provided, select and mention the 1-2 most relevant ones that directly align with the job's needs.
            - Subtly weave in the specified "{key_points}" to highlight your strengths.
            - Keep the email brief, professional, and focused.
            - End with a clear call to action, suggesting a brief chat about the opportunity.

            Start the email with a compelling subject line. Do not provide any preamble before the email content.

            ### EMAIL (NO PREAMBLE):
            """
        )
        chain_email = prompt_email | self.llm
        res = chain_email.invoke({"job_description": str(job), "link_list": links, "key_points": key_points,"tone": tone,"purpose": purpose})
        return res.content


if __name__ =='__main__':
    print(os.getenv("GROQ_API_KEY"))