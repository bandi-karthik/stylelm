def build_prompt(current_ddl):
    prompt_object = s3_client.get_object(Bucket="de-copilot-s3", Key="prompt/llm_prompt.txt")
    prompt_template = prompt_object["Body"].read().decode("utf-8")
    ddl_json = json.dumps(current_ddl, indent=2)
    return prompt_template.replace("{ddl_obj}", ddl_json)


def call_gemini(payload, table):
    try:
        api_key = os.environ["GEMINI_API_KEY"]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent?key={api_key}"
        request_body = {"contents": [{"parts": [{"text": payload}]}]}
        response = http.request(
            "POST",
            url,
            body=json.dumps(request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        response_json = json.loads(response.data.decode("utf-8"))
        model_text = response_json["candidates"][0]["content"]["parts"][0]["text"]
        contract_json = json.loads(re.sub(r"```json\n?|```", "", model_text).strip())
        s3_client.put_object(
            Bucket="de-copilot-s3",
            Key=f"contracts/{table}.json",
            Body=json.dumps(contract_json, indent=2),
            ContentType="application/json",
        )
    except Exception as exc:
        print("error in call_gemini:", str(exc))
