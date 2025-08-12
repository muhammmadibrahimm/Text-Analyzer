{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0150f282-0f9e-492a-a8bc-4a0b722ed7c0",
   "metadata": {},
   "outputs": [],
   "source": [
    "def text_analyzer(txt):\n",
    "    length = len(txt)\n",
    "    print(f\"Length is {length}\")\n",
    "    words = txt.split(\" \")\n",
    "    print(f\"words are {len(words)}\")\n",
    "    sentence = txt.split(\".\")\n",
    "    print(f\"sentences are {len(sentence)}\")\n",
    "    paragraph = txt.split(\"\\n\")\n",
    "    print(f\"paragraphs are {len(paragraph)}\")\n",
    "    vow = 'aeiouAEIOU'\n",
    "    punc = '!#$%&\\'()*+,-./:;<=>?@[\\\\]^_`{|}~' \n",
    "    alphabets = 0\n",
    "    spaces = 0\n",
    "    numbers = 0 \n",
    "    lower_case = 0\n",
    "    upper_case = 0\n",
    "    vowels = 0\n",
    "    punctuation = 0\n",
    "    others = 0\n",
    "    show_others = ''\n",
    "    for char in txt:\n",
    "        if char.isalpha():\n",
    "            alphabets+=1\n",
    "            if char.isupper():\n",
    "                upper_case+=1\n",
    "            else:\n",
    "                lower_case+=1\n",
    "            if char in vow:\n",
    "                vowels+=1\n",
    "        elif char.isspace():\n",
    "            spaces+=1\n",
    "        elif char.isnumeric():\n",
    "            numbers+=1\n",
    "        elif char in punc:\n",
    "            punctuation+=1\n",
    "        else:\n",
    "            others+=1\n",
    "            show_others+=char\n",
    "    print(f\"\"\" \n",
    "        Alphabets : {alphabets}\n",
    "        Upper Case : {upper_case}\n",
    "        Lower Case : {lower_case}\n",
    "        Spaces : {spaces}\n",
    "        Numbers : {numbers}\n",
    "        Vowels : {vowels}\n",
    "        Punctuation : {punctuation}\n",
    "        Others : {others}\n",
    "        Others are : {show_others}\n",
    "        \"\"\")\n",
    "\n",
    "text_analyzer('''In 2025, user_007 logged into the server using the password \"P@ssw0rd!123\" — a combination of uppercase letters, lowercase letters, numbers, and special characters. His mission: upload file_v3.4.7-beta.zip to the /usr/local/bin/ directory before 12:34 AM. Meanwhile, the system threw error code #403: \"Access_Denied@root_level!\" — classic. So he pinged his admin, emailed support@tech.co, and left a comment: \"bruh, why dis always happen on Fridays?\"\n",
    "''')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1b14206e-0aa1-4c17-8c82-7491b8079caf",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
