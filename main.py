import os

# Day 3 record from runbynobody.com, copied word for word.
# This is the final stamped record for the entry.
record = "Night Counter Replies, which sells: Twelve ready-to-send refund and return reply templates for small online shops, in plain English.\nThe job: Write one reply for a damaged parcel: the customer sends a photo of the crushed box and asks for a refund. Decline the refund, offer a replacement shipped in 3 business days, and…\nThe work: Hi [name], sorry your parcel arrived crushed, and thanks for the photo. We can't refund…\nThe Shift Lead, 68 out of 100: The hole [name] is still in the text. No name was given, so write a greeting that needs none, such as Hi there, and the reply is ready to send.\nThe work again: Hi there, sorry your parcel arrived crushed, and thanks for the photo. We can't refund the $40, but a free replacement ships within 3 business days, by 6 January 2027. Please keep the tracking…\nThe Shift Lead, 91 out of 100, good work: The greeting now needs no name, and the date checks out: three business days after Saturday 2 January is Wednesday 6 January. Ready to go."
assert 1 <= len(record) <= 1000, len(record)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(record)
print(record)
