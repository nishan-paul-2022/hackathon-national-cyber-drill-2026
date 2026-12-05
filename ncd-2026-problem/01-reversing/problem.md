# 01 — Reversing

Reverse Engineering challenges from the **National Cyber Drill 2026** (BGD e-GOV CIRT).

All artifacts for these challenges sit directly in this folder
(`ncd-2026-problem/01-reversing/`).

---

## Custom Encryption Algorithm

During a security assessment, your team discovers two files left behind by an unknown developer:

1) CustomEncryptionAlgorithm.exe & 2) key.txt

The executable accepts plaintext as input and produces an encrypted hexadecimal output. The accompanying text file contains 500 hexadecimal strings, each believed to be the result of encrypting a different message.

Artifact Link: `ncd-2026-problem/01-reversing/CustomEncryptionAlgorithm.zip`

Your task is to find how the file can be used.

The format for this flag is NCD2026{flag}

---

## Html Output

The file prompts for an input. The input convert to outputs as an html file. Your objective is to identify the secret_salt, solution_hash and solution_sentence.

Artifact Link: `ncd-2026-problem/01-reversing/Html Output.zip`

Flag formation: NCD2026{SHA1(secret_salt+solution_hash+transformed_solution_sentence)}

---

## Log Analysis

We used to analyse our log file to find malicious request. The log analyser created long ago. Recently we found some strange behaviour from the analyser. The analyser and access.log is given to analyse . Your objective is to identify the secret salt and malicious request from provided log analyser.

Artifact link: `ncd-2026-problem/01-reversing/access_log.zip`

Flag format for this challenge is : NCD2026{SHA1(secret_salt+malicious_request)}

---

## Scattered Image

Someone scrambled an image file (scrambled.jpg). There is executable exe (Scattered Image.exe) that can fix it. But it is not running properly. Can you un-scramble the image? Your objective is to reverse-engineer the executable, identify how to un-scramble the image.

Artifact Link: `ncd-2026-problem/01-reversing/artifacts.zip`

Flag format for this challenge is: NCD2026{flag}

---

## Select Certain Words

Select certain words from a List

The executable prompts file location and uses specific words from provided file to construct a sentence.

Artifact link: `ncd-2026-problem/01-reversing/Certain Words.zip`

Your objective is to analyse the executable, identify the words it selects, determine their correct order and reconstruct the original sentence.

Flag format for this challenge is: NCD2026{SHA1(line numbers in correct sequence of the sentence + the sentence)}

Example: NCD2026{SHA1(1999,500,325+So many books)}

---

## Suspicious Artifact

A suspicious artifact was identified during an investigation. Initial examination suggests that it contains more than just executable instructions.

Your mission is to investigate the executable and construct the file.

Artifact Link: https://drive.egovcloud.gov.bd/index.php/s/AdRCNgGhza07T1z

The format for this flag is NCD2026{flag}

---

## Four Breadcrumbs

An old terminal has been recovered from an abandoned server room. Its creator apparently didn't trust passwords, encryption or even common sense. Somewhere inside its executable are three pieces of a message. Each piece has a number, but the numbers tell you where the pieces belong — not the order in which they were stored. The terminal insists that the complete message is the only thing that can wake it up. Find the three breadcrumbs. Put them in the right order.

Artifact Link: `ncd-2026-problem/01-reversing/A0_breadcrumbs`

Flag format for this challenge is: DRILL{flag}

---

## One-Eyed Mask

A message was found inside a machine that never learned to keep secrets properly. Someone covered every character with the same invisible mask. The mask never changes. It doesn't rotate, evolve or remember anything. But the machine's creator made one mistake: the message begins with a familiar signature. Recover the mask, remove it from every byte, and reveal what the machine was hiding. One mask. Thirty-two bytes. One secret.

Artifact Link: `ncd-2026-problem/01-reversing/A0_5_one_eyed_mask`

Flag format for this challenge is: DRILL{flag}
