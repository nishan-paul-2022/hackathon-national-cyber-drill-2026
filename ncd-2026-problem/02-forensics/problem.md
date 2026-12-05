# 02 · Digital Forensics

> **National Cyber Drill 2026** — Digital Forensics category (BGD e-GOV CIRT)

---

## About this challenge

A single forensic image drives all 18 questions below. Follow the answer format
stated in each question.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/02-forensics/evidence.001` |
| **Timestamps** | submit in BDT (GMT+6 / UTC+6), 24-hour format |

## Question index

| # | Question | Flag format |
|:-:|:--|:--|
| 1 | [Evidence Integrity](#question-1--evidence-integrity) | `NCD2026{last 8 of SHA-1}` |
| 2 | [File System Identification](#question-2--file-system-identification) | `NCD2026{File system name}` |
| 3 | [Disk Geometry](#question-3--disk-geometry) | `NCD2026{Sector size in bytes}` |
| 4 | [Starting Sector](#question-4--starting-sector) | `NCD2026{Sector number}` |
| 5 | [User Account Attribution](#question-5--user-account-attribution) | `NCD2026{Full Name, Email Address}` |
| 6 | [File Content Analysis](#question-6--file-content-analysis) | `NCD2026{Email address}` |
| 7 | [Hash-Based File Identification](#question-7--hash-based-file-identification) | `NCD2026{filename.extension}` |
| 8 | [Browser History Analysis](#question-8--browser-history-analysis) | `NCD2026{YYYY-MM-DD, HH:MM}` |
| 9 | [Thinking Beyond the Evidence](#question-9--thinking-beyond-the-evidence) | `NCD2026{Place, City}` |
| 10 | [Concert Name](#question-10--concert-name) | `NCD2026{Concert name}` |
| 11 | [Concert Year](#question-11--concert-year) | `NCD2026{YYYY}` |
| 12 | [Password-Protected Documents](#question-12--password-protected-documents) | `NCD2026{filename.extension, YYYY-MM-DD, HH:MM}` |
| 13 | [Excel Password](#question-13--excel-password) | `NCD2026{Password}` |
| 14 | [Excel Author](#question-14--excel-author) | `NCD2026{Author's name}` |
| 15 | [NTFS File Timestamps](#question-15--ntfs-file-timestamps) | `NCD2026{YYYY-MM-DD, HH:MM}` |
| 16 | [Security Identifiers](#question-16--security-identifiers) | `NCD2026{last 8 of SID}` |
| 17 | [Location Analysis](#question-17--location-analysis) | `NCD2026{Full Name, Number of Photos}` |
| 18 | [US Location & Date](#question-18--us-location--date) | `NCD2026{Place, YYYY-MM-DD, HH:MM}` |

---

## Question 1 · Evidence Integrity

Digital forensic investigations require maintaining the integrity of acquired evidence. Before analyzing a forensic image, an investigator should verify that the image has not been altered or corrupted. Cryptographic hash algorithms, such as SHA-1 and SHA-256 can be used to calculate and compare hash values to verify evidence integrity. Verify the integrity of the provided forensic image using its embedded acquisition hash.

> What is the SHA-1 hash value of the image?

| | |
|:--|:--|
| **Flag format** | `NCD2026{Submit only the last 8 characters of the SHA-1 hash}` |

---

## Question 2 · File System Identification

A file system organizes and manages data stored on a storage device. Different file systems use different structures to manage files, directories and storage allocation. Identifying the file system is an important step in forensic examination.

> Identify the file system type used in the allocated space of the forensic image.

| | |
|:--|:--|
| **Flag format** | `NCD2026{File system name}` |

---

## Question 3 · Disk Geometry

A disk image contains data organized into sectors. The sector size represents the number of bytes in each logical or physical sector, depending on the disk configuration. Disk structures are organized using sector addresses. The starting sector identifies the first sector of a particular partition or allocated region. This information helps forensic investigators determine the physical location of data within a disk image.

> What is the sector size of the provided forensic image?

| | |
|:--|:--|
| **Flag format** | `NCD2026{Sector size in bytes}` |

---

## Question 4 · Starting Sector

> What is the starting sector number of the allocated space?

| | |
|:--|:--|
| **Flag format** | `NCD2026{Sector number}` |

---

## Question 5 · User Account Attribution

Digital forensic investigators often examine user account information to identify individuals associated with a device. User profiles, account configuration files and application artifacts may contain information such as usernames, full names and email addresses.

> Identify the full name and email address associated with the user account named "Smith".

| | |
|:--|:--|
| **Flag format** | `NCD2026{Full Name, Email Address}` |

---

## Question 6 · File Content Analysis

Files may contain information related to specific activities, tools or techniques. Searching document contents, filenames and associated metadata can help investigators identify relevant evidence even when the files are not immediately obvious.

> Identify the email address of the first author of the document titled "Measuring the Impact of Globalization".

| | |
|:--|:--|
| **Flag format** | `NCD2026{Email address}` |

---

## Question 7 · Hash-Based File Identification

Searching through thousands of files manually can be time-consuming. Cryptographic hashes provide a convenient way to identify files. By calculating a file's hash value and comparing it with a known hash, investigators can locate a specific file without relying on its filename.

> Identify the filename of the file matching the following MD5 hash value.

| | |
|:--|:--|
| **MD5** | `36bf3bc401bd13278f18d4eafd876540` |
| **Flag format** | `NCD2026{filename.extension}` |

---

## Question 8 · Browser History Analysis

Web browsers maintain records of visited websites and related activities. Browser history databases may contain URLs, visit timestamps and other browsing information. These artifacts can help investigators reconstruct a user's online activities and establish timelines.

> Determine the date and time when the following URL was visited.

| | |
|:--|:--|
| **URL** | `http://www.passwordunlocker.com/images/how_to_use/sta-reset-button.jpg` |
| **Flag format** | `NCD2026{YYYY-MM-DD, HH:MM}` (BDT, UTC+6) |

---

## Question 9 · Thinking Beyond the Evidence

Digital forensic investigations should not always be limited to the contents of a forensic image. Sometimes, investigators need to correlate evidence with publicly available information from external sources. Open-Source Intelligence (OSINT) involves collecting and analyzing information from publicly accessible sources to support an investigation.

> Identify the location where Micki Free's concert took place.

| | |
|:--|:--|
| **Flag format** | `NCD2026{Place, City}` |

---

## Question 10 · Concert Name

> What was the name of the concert?

| | |
|:--|:--|
| **Flag format** | `NCD2026{Concert name}` |

---

## Question 11 · Concert Year

> In which year did the concert take place?

| | |
|:--|:--|
| **Flag format** | `NCD2026{YYYY}` |

---

## Question 12 · Password-Protected Documents

Password-protected documents are commonly encountered during digital forensic investigations. Investigators may need to identify protected files, examine their metadata, and use appropriate password recovery techniques to access their contents. Even when a file cannot be opened, its file system metadata may provide valuable information.

> Locate the password-protected Excel file in the forensic image. What is its last modification date and time?

| | |
|:--|:--|
| **Flag format** | `NCD2026{filename.extension, YYYY-MM-DD, HH:MM}` |

---

## Question 13 · Excel Password

> What password is required to open the password-protected Excel file identified earlier?

| | |
|:--|:--|
| **Flag format** | `NCD2026{Password}` |

---

## Question 14 · Excel Author

> Identify the author of the password-protected Excel file.

| | |
|:--|:--|
| **Flag format** | `NCD2026{Author's name}` |

---

## Question 15 · NTFS File Timestamps

The Master File Table (MFT) is a core component of the NTFS file system. It maintains records containing information about files and directories, including timestamps and other metadata. MFT timestamps can help investigators reconstruct file activities and timelines.

> What is the MFT modification date and time of the Excel file identified in Question 12?

| | |
|:--|:--|
| **Flag format** | `NCD2026{YYYY-MM-DD, HH:MM}` |

---

## Question 16 · Security Identifiers

Windows uses Security Identifiers (SIDs) to uniquely identify security principals, such as user accounts and groups. SIDs are stored in various Windows artifacts and can help investigators associate files and activities with specific user accounts.

> Identify the file owner SID associated with the Excel file identified in Question 12.

| | |
|:--|:--|
| **Flag format** | `NCD2026{Submit only the last 8 characters of the SID}` |

---

## Question 17 · Location Analysis

Location information embedded in digital artifacts can help investigators determine where a device or its user may have been. Location-related data from applications, browser records and other sources can provide valuable investigative leads.

> Identify the person who visited "Anfield" and determine how many photographs were taken at that location.

| | |
|:--|:--|
| **Flag format** | `NCD2026{Full Name, Number of Photos}` |

---

## Question 18 · US Location & Date

> Based on the person identified in Question 17, determine which place he visited in the United States and the date of his visit.

| | |
|:--|:--|
| **Flag format** | `NCD2026{Name of the place, YYYY-MM-DD, HH:MM}` |
