import pywhatkit as pw

txt = """ hello world 1234!@#$%^&*()_+[];',./{}|:"<>?`~ i am a demo text 5678!@#$%^&*()_+[];',./{}|:"<>?`~
    this is a demo text to show the capabilities of pywhatkit text to hand writing conversion feature.
"""

pw.text_to_handwriting(txt, "demo1.png", [0, 0, 138])
print("Converted to handwritten image and saved as demo.png")