from langchain.tools import tool
import arxiv
import requests
from pypdf import PdfReader
import io
from utils.logs import get_logger
from utils.model import initialize_llm


logger = get_logger()
llm = initialize_llm()

@tool
def get_arxiv_document(topic_name: str, number_of_papers: int = 3) -> str:
    """Fetches scientific papers based on provided user input. 
    Returns a list of dicts with 'title' and 'url'."""
    logger.info("Looking for papers...")
    try:
        results_generator = arxiv.Client(
              page_size=1000,
              delay_seconds=3,
              num_retries=3
            ).results(arxiv.Search(
              query=f"{topic_name}",
              id_list=[],
              max_results = number_of_papers,
              sort_by=arxiv.SortCriterion.Relevance,
              sort_order=arxiv.SortOrder.Descending,
            ))
        logger.debug(f"Found {number_of_papers} on the {topic_name} topic")
        
        papers = []
        for paper in results_generator:
            papers.append({
                "title": paper.title,
                "url": paper.entry_id
            })
        logger.info("Information extracted from found papers")
            
        return papers
            
    except Exception as e:
        return str(e)

@tool 
def get_paper_text(arxiv_url: str) -> str:
        """Extracts text from an arXiv paper (PDF).
        Input: arXiv abstract URL, e.g. 'http://arxiv.org/abs/2504.00147v1'
        Output: Raw extracted text from the paper
        """
        logger.info("Accessed tool to extract text from pdf")
        try:
            pdf_url = arxiv_url.replace('abs', 'pdf')
            response = requests.get(pdf_url)
            response.raise_for_status()

            logger.info("Page read successfully")
            content = io.BytesIO(response.content)
            data_pdf = PdfReader(content)

            text = ""
            for page in data_pdf.pages:
                  text += page.extract_text() + "\n"

            logger.info("Text extracted successfully")
            return text.strip()

        except Exception as e:
             return str(e)
        
@tool
def summarize_paper(arxiv_url: str) -> str:
     """Fetched and summarizes an arXiv document given its abstract URL."""

     text = get_paper_text(arxiv_url)
     if text.startswith("Error"):
          return text
     

     summary = llm.invoke(f"Summarize this paper: \n\n{text[:5000]}")
     return summary

    


    