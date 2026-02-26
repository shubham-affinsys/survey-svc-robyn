#wrapper_get_data_genai
from core.utils import wrappers
import logging
import requests
import base64
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    def download_pdf(url):
        response = requests.get(url,timeout=30)
        if response.status_code != 200:
            raise Exception(f"Failed to download PDF: {response.status_code}")
        return response.content

    def upload_pdf_file(endpoint_url, file_bytes, filename="document.pdf"):
        file_data=base64.b64encode(file_bytes).decode('utf-8')
        data_uri =f"data:application/pdf;base64,{file_data}"
        files = {
          "tenant": f"{self.slots.get('tenant')}",
            'base64_pdf': data_uri,
            "template":"Invoice_new"
        }
        print(files)
        response = requests.post(endpoint_url, json=files,timeout=30)
        if response.status_code == 200:
            print("Upload successful:", response.json())
        else:
            print("Upload failed:", response.status_code, response.text)
        return response.json()

    pdf_url = self.slots.get("slot_invoice_file")
    print(pdf_url)

    api_endpoint = self.slots.get("LLM_HOST_URL")
    api_endpoint += "/llm/extract/generate/"

    try:
        pdf_bytes = download_pdf(pdf_url)
        file_data_raw = upload_pdf_file(api_endpoint, pdf_bytes)
        if "NONCOMP" in file_data_raw[0].get("value") :
            self.slots['slot_complaince_check']="Non Compliant with UCP 600 Article 18"
        else:
            self.slots['slot_complaince_check']="Compliant with UCP 600 Article 18"
            
        file_data_extracted = "<br>".join(f"{item['id']}:{item['value']}" for item in file_data_raw)
        self.slots['slot_extracted_data'] = file_data_extracted
    except Exception as e:
        print("Error:", str(e))