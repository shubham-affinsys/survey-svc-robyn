def run():
    global tenant
    global channel_code
    payload = json.dumps({
      "force_send": True,
      "tenant": {tenant},
      "service": "bot",
      "channel_details": [
        {
          "user_id": "xyz",
          "provider": "internal-users",
          "channel_name": channel_code,
          "input_slots": {
            "slot_user_name": "Shubh",
            "slot_image_url": "https://beta1.studio.bankbuddy.me/images/TransactionHistory.pdf"
          }
        }
      ],
      "content": {
        "title": "welcome",
        "subtitle": "Bank Balance",
        "media": {
          "image_url": "https://beta1.studio.bankbuddy.me/images/TransactionHistory.pdf"
        },
        "buttons": [
          {
            "title": "Hi",
            "payload": "hi",
            "type": "payload"
          }
        ]
      }
    })
