# Digital Forensics

## Instructions

- All timestamps must be submitted in BDT (GMT+6 / UTC+6), using the 24-hour format.
- Use the artifact for all forensic question and follow the specified answer format in each question.

**Artifact Link:** `problem/06-reversing/ncd-2026-digital-forensic/evidence.001`

---

## Question 1: Evidence Integrity

Digital forensic investigations require maintaining the integrity of acquired evidence. Before analyzing a forensic image, an investigator should verify that the image has not been altered or corrupted. Cryptographic hash algorithms, such as SHA-1 and SHA-256 can be used to calculate and compare hash values to verify evidence integrity. Verify the integrity of the provided forensic image using its embedded acquisition hash.

**Question:** What is the SHA-1 hash value of the image?

**Flag format:** `NCD2026{Submit only the last 8 characters of the SHA-1 hash}`

---

## Question 2: File System Identification

A file system organizes and manages data stored on a storage device. Different file systems use different structures to manage files, directories and storage allocation. Identifying the file system is an important step in forensic examination.

**Question:** Identify the file system type used in the allocated space of the forensic image.

**Flag format:** `NCD2026{File system name}`

---

## Question 3: Disk Geometry

A disk image contains data organized into sectors. The sector size represents the number of bytes in each logical or physical sector, depending on the disk configuration. Disk structures are organized using sector addresses. The starting sector identifies the first sector of a particular partition or allocated region. This information helps forensic investigators determine the physical location of data within a disk image.

**Question:** What is the sector size of the provided forensic image?

**Flag format:** `NCD2026{Sector size in bytes}`

---

## Question 4

**Question:** What is the starting sector number of the allocated space?

**Flag format:** `NCD2026{Sector number}`

---

## Question 5: User Account Attribution

Digital forensic investigators often examine user account information to identify individuals associated with a device. User profiles, account configuration files and application artifacts may contain information such as usernames, full names and email addresses.

**Question:** Identify the full name and email address associated with the user account named "Smith".

**Flag format:** `NCD2026{Full Name, Email Address}`

---

## Question 6: File Content Analysis

Files may contain information related to specific activities, tools or techniques. Searching document contents, filenames and associated metadata can help investigators identify relevant evidence even when the files are not immediately obvious.

**Question:** Identify the email address of the first author of the document titled "Measuring the Impact of Globalization".

**Flag format:** `NCD2026{Email address}`

---

## Question 7: Hash-Based File Identification

Searching through thousands of files manually can be time-consuming. Cryptographic hashes provide a convenient way to identify files. By calculating a file's hash value and comparing it with a known hash, investigators can locate a specific file without relying on its filename.

**Question:** Identify the filename of the file matching the following MD5 hash value.

**MD5:** `36bf3bc401bd13278f18d4eafd876540`

**Flag format:** `NCD2026{filename.extension}`

---

## Question 8: Browser History Analysis

Web browsers maintain records of visited websites and related activities. Browser history databases may contain URLs, visit timestamps and other browsing information. These artifacts can help investigators reconstruct a user's online activities and establish timelines.

**Question:** Determine the date and time when the following URL was visited:

**URL:** `http://www.passwordunlocker.com/images/how_to_use/sta-reset-button.jpg`

**Flag format:** `NCD2026{YYYY-MM-DD, HH:MM}` (BDT, UTC+6)

---

## Question 9: Thinking Beyond the Evidence

Digital forensic investigations should not always be limited to the contents of a forensic image. Sometimes, investigators need to correlate evidence with publicly available information from external sources. Open-Source Intelligence (OSINT) involves collecting and analyzing information from publicly accessible sources to support an investigation.

**Question:** Identify the location where Micki Free's concert took place.

**Flag format:** `NCD2026{Place, City}`

---

## Question 10

**Question:** What was the name of the concert?

**Flag format:** `NCD2026{Concert name}`
