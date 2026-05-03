def build_prompt(cur_ddl):
    prompt = s3_client.get_object(Bucket = 'de-copilot-s3',Key='prompt/llm_prompt.txt')
    prompt = prompt['Body'].read()
    prompt = prompt.decode('utf-8')
           
    glue_ddl = json.dumps(cur_ddl,indent = 2)
    
    final_prompt = prompt.replace("{ddl_obj}", glue_ddl)
    
    return final_prompt

def call_gemini(payload,table):
    try:
        api_key = os.environ['GEMINI_API_KEY']
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent?key={api_key}"
        
        headers = {"Content-Type": "application/json"}
        data = {"contents": [{"parts": [{"text": payload}]}]}
        
        encoded_data = json.dumps(data).encode("utf-8")
        
        resp = http.request("POST", url, body=encoded_data, headers=headers)
        

        resp_json = json.loads(resp.data.decode("utf-8"))
        text = resp_json["candidates"][0]["content"]["parts"][0]["text"]
        clean_json_str = re.sub(r"```json\n?|```", "", text).strip()
        cleaned_json = json.loads(clean_json_str)
        
        s3_client.put_object(Bucket='de-copilot-s3',Key=f'contracts/{table}.json',Body=json.dumps(cleaned_json, indent=2),ContentType='application/json')

    except Exception as e:
        print("error in call_gemini:", str(e))
