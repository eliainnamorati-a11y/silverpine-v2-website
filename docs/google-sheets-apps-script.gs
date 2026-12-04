/**
 * SILVERPINE AG — GOOGLE SHEETS + GOOGLE DRIVE + EMAIL LEAD RECEIVER
 *
 * 1-MINUTE SETUP IN YOUR OPEN GOOGLE SHEET:
 * 1. Create a Google Sheet named: "Silverpine Website Leads"
 * 2. Click Extensions -> Apps Script
 * 3. Delete any default code and paste this entire script
 * 4. Click Save (Ctrl+S / Cmd+S)
 * 5. Click Deploy -> New deployment -> Type: Web app
 *    - Execute as: Me
 *    - Who has access: Anyone
 * 6. Click Deploy -> Authorize access -> Copy the Web App URL (ends in /exec)
 * 7. Paste that URL into assets/js/sp-forms.js (line 8: SILVERPINE_FORM_ENDPOINT)
 */

const NOTIFY_EMAIL = "sales@silverpine.ch";
// Backup notification email:
const BACKUP_EMAIL = "elia.innamorati@gmail.com";
const UPLOAD_FOLDER_NAME = "Silverpine Land Uploads";

function doPost(e) {
  try {
    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    const data = JSON.parse(raw);

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheets()[0];

    // Auto-create clean header row if Sheet is brand new
    if (sheet.getLastRow() === 0) {
      sheet.appendRow([
        "Timestamp",
        "Page",
        "Form Type",
        "Name",
        "Email",
        "Phone",
        "Capacity",
        "Project / Location",
        "Plot Size",
        "Message",
        "Attachment"
      ]);
      sheet.getRange(1, 1, 1, 11).setFontWeight("bold");
      sheet.setFrozenRows(1);
    }

    // Optional PDF / PNG attachment -> save to private Google Drive folder
    let fileUrl = "";
    let emailAttachments = [];
    if (data.fileBase64 && data.fileName) {
      const bytes = Utilities.base64Decode(data.fileBase64);
      const safeName = Utilities.formatDate(new Date(), "Europe/Zurich", "yyyyMMdd-HHmm_") +
        String(data.fileName).replace(/[^\w.\-() ]+/g, "_");
      const blob = Utilities.newBlob(bytes, data.fileMimeType || "application/octet-stream", safeName);

      const folders = DriveApp.getFoldersByName(UPLOAD_FOLDER_NAME);
      const folder = folders.hasNext() ? folders.next() : DriveApp.createFolder(UPLOAD_FOLDER_NAME);
      const savedFile = folder.createFile(blob);
      fileUrl = savedFile.getUrl();
      emailAttachments.push(blob);
    }

    const zurichTime = Utilities.formatDate(new Date(), "Europe/Zurich", "yyyy-MM-dd HH:mm:ss");

    sheet.appendRow([
      zurichTime,
      data.page || "",
      data.formType || "",
      data.name || "",
      data.email || "",
      data.phone || "",
      data.capacity || "",
      data.projectOrLocation || "",
      data.plotSize || "",
      data.message || "",
      fileUrl
    ]);

    // Send instant formatted email notification
    const subject = "[Silverpine Lead] " + (data.formType || "Website Inquiry") +
      (data.projectOrLocation ? " — " + data.projectOrLocation : "") +
      (data.name ? " (" + data.name + ")" : "");

    const bodyLines = [
      "New submission received via silverpine.ch",
      "--------------------------------------------------",
      "Time (Zurich):      " + zurichTime,
      "Page:               " + (data.page || "—"),
      "Form Type:          " + (data.formType || "—"),
      "Name:               " + (data.name || "—"),
      "Email:              " + (data.email || "—"),
      "Telephone:          " + (data.phone || "—"),
      data.capacity ? "Capacity:           " + data.capacity : null,
      data.projectOrLocation ? "Project / Location: " + data.projectOrLocation : null,
      data.plotSize ? "Plot Size / Parcel: " + data.plotSize : null,
      "",
      "Message / Notes:",
      data.message || "—",
      "",
      fileUrl ? "Uploaded Document (Google Drive): " + fileUrl : null,
      "Logged in Google Sheet: " + ss.getUrl()
    ].filter(Boolean).join("\n");

    const recipients = BACKUP_EMAIL ? NOTIFY_EMAIL + "," + BACKUP_EMAIL : NOTIFY_EMAIL;
    const mailOpts = {
      name: "Silverpine Website",
      replyTo: data.email || NOTIFY_EMAIL
    };
    if (emailAttachments.length) {
      mailOpts.attachments = emailAttachments;
    }

    MailApp.sendEmail(recipients, subject, bodyLines, mailOpts);

    return ContentService
      .createTextOutput(JSON.stringify({ status: "ok" }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ status: "error", message: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
