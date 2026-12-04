/**
 * Silverpine AG — Unified Lead Form Handler (Google Sheets + Google Drive + Email)
 *
 * SETUP:
 * Paste your deployed Google Apps Script Web App URL below (ends with /exec).
 * See docs/google-sheets-apps-script.gs for the exact 1-minute setup script.
 */
window.SILVERPINE_FORM_ENDPOINT = window.SILVERPINE_FORM_ENDPOINT || "https://script.google.com/macros/s/AKfycbzPrSl0ag4d--cpA_KwjJyKKkjSXfZz9JkkbgLF7lY1BxjmYutFPdMZ6L5gWDkdW1_g/exec";

(function () {
  var MAX_FILE_BYTES = 10 * 1024 * 1024; // 10 MB
  var ALLOWED_EXT = /\.(pdf|png|jpe?g)$/i;

  function readFileAsBase64(file) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onload = function () {
        var result = String(reader.result || "");
        var commaIdx = result.indexOf(",");
        resolve(commaIdx !== -1 ? result.slice(commaIdx + 1) : result);
      };
      reader.onerror = function () {
        reject(new Error("Could not read file."));
      };
      reader.readAsDataURL(file);
    });
  }

  function getVal(form, selectors) {
    for (var i = 0; i < selectors.length; i++) {
      var el = form.querySelector(selectors[i]);
      if (el && typeof el.value === "string") {
        var v = el.value.trim();
        if (v) return v;
      }
    }
    return "";
  }

  function showFeedback(form, msg, isError) {
    var box =
      form.querySelector(".sp-form-feedback") ||
      form.querySelector(".sp-form-success") ||
      document.getElementById("spFormSuccess");
    if (!box) return;
    box.textContent = msg;
    box.style.borderColor = isError ? "rgba(180, 60, 60, 0.55)" : "";
    box.classList.add("is-shown");
  }

  function clearFeedback(form) {
    var box =
      form.querySelector(".sp-form-feedback") ||
      form.querySelector(".sp-form-success") ||
      document.getElementById("spFormSuccess");
    if (box) {
      box.classList.remove("is-shown");
    }
  }

  function bindForm(form) {
    if (!form || form.dataset.spWebhookBound === "1") return;
    form.dataset.spWebhookBound = "1";

    // Inject hidden anti-spam honeypot field
    if (!form.querySelector('input[name="_sp_hp"]')) {
      var hp = document.createElement("input");
      hp.type = "text";
      hp.name = "_sp_hp";
      hp.tabIndex = -1;
      hp.autocomplete = "off";
      hp.setAttribute("aria-hidden", "true");
      hp.style.cssText = "position:absolute;left:-9999px;width:1px;height:1px;opacity:0;pointer-events:none;";
      form.appendChild(hp);
    }

    // Show selected filename cleanly on any file input
    var fileInput = form.querySelector('input[type="file"]');
    var fileLabel = form.querySelector(".sp-file-name");
    if (fileInput && fileLabel) {
      fileInput.addEventListener("change", function () {
        var f = fileInput.files && fileInput.files[0];
        if (!f) {
          fileLabel.textContent = "PDF or PNG (optional, max 10 MB)";
          return;
        }
        var mb = (f.size / (1024 * 1024)).toFixed(1);
        fileLabel.textContent = f.name + " (" + mb + " MB)";
      });
    }

    form.addEventListener("submit", async function (e) {
      e.preventDefault();
      e.stopImmediatePropagation();
      clearFeedback(form);

      // Bot honeypot check
      var hpField = form.querySelector('input[name="_sp_hp"]');
      if (hpField && hpField.value) {
        showFeedback(form, "Thank you. Your inquiry has been received.", false);
        form.reset();
        return;
      }

      // Standard HTML5 validation check
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }

      // Validate optional file attachment
      var fileObj = fileInput && fileInput.files && fileInput.files[0] ? fileInput.files[0] : null;
      if (fileObj) {
        if (!ALLOWED_EXT.test(fileObj.name)) {
          showFeedback(form, "Please upload a PDF, PNG, or JPG file.", true);
          return;
        }
        if (fileObj.size > MAX_FILE_BYTES) {
          showFeedback(form, "The attached file exceeds the 10 MB limit. Please upload a smaller file or email sales@silverpine.ch.", true);
          return;
        }
      }

      var submitBtn = form.querySelector('button[type="submit"]');
      var submitSpan = submitBtn ? submitBtn.querySelector("span") : null;
      var origLabel = submitSpan ? submitSpan.textContent : (submitBtn ? submitBtn.textContent : "");
      if (submitBtn) submitBtn.disabled = true;
      if (submitSpan) submitSpan.textContent = "Sending...";

      try {
        var first = getVal(form, ['[name="first_name"]', "#p-fname", "#d-fname", "#spGenFirst"]);
        var last = getVal(form, ['[name="last_name"]', "#p-lname", "#d-lname", "#spGenLast"]);
        var fullName = getVal(form, ['[name="name"]', "#spLandName", "#spCLandName"]) || (first + " " + last).trim();

        var payload = {
          timestamp: new Date().toISOString(),
          page: form.getAttribute("data-sp-page") || document.title || window.location.pathname,
          formType: form.getAttribute("data-sp-form-type") || form.id || "Website Inquiry",
          name: fullName,
          email: getVal(form, ['[type="email"]', '[name="email"]']),
          phone: getVal(form, ['[type="tel"]', '[name="phone"]']),
          capacity: getVal(form, ['[name="role"]', "#spLandRole", "#spCLandRole"]),
          projectOrLocation: getVal(form, ['[name="topic"]', '[name="location"]', "#spGenTopic", "#spLandLocation", "#spCLandLoc"]) || form.getAttribute("data-sp-default-project") || "",
          plotSize: getVal(form, ['[name="plot_size"]', "#spLandSize", "#spCLandSize"]),
          message: getVal(form, ["textarea"]),
          sourceUrl: window.location.href,
          fileName: "",
          fileMimeType: "",
          fileBase64: ""
        };

        if (fileObj) {
          payload.fileName = fileObj.name;
          payload.fileMimeType = fileObj.type || (fileObj.name.toLowerCase().endsWith(".pdf") ? "application/pdf" : "image/png");
          payload.fileBase64 = await readFileAsBase64(fileObj);
        }

        var endpoint = (window.SILVERPINE_FORM_ENDPOINT || "").trim();
        if (endpoint) {
          // Use text/plain to bypass CORS preflight with Google Apps Script Web Apps
          await fetch(endpoint, {
            method: "POST",
            mode: "no-cors",
            headers: { "Content-Type": "text/plain;charset=utf-8" },
            body: JSON.stringify(payload)
          });
        }

        var successText =
          form.getAttribute("data-sp-success") ||
          "Thank you. Your inquiry has been received — our team will respond directly in strict confidence.";
        showFeedback(form, successText, false);
        form.reset();
        if (fileLabel) fileLabel.textContent = "PDF or PNG (optional, max 10 MB)";
      } catch (err) {
        showFeedback(form, "Something went wrong while sending your inquiry. Please email sales@silverpine.ch or call +41 79 395 49 58.", true);
      } finally {
        if (submitBtn) submitBtn.disabled = false;
        if (submitSpan) submitSpan.textContent = origLabel;
      }
    }, true);
  }

  function initAllSilverpineForms() {
    var ids = ["spInquiryForm", "spGeneralContactForm", "spContactLandForm", "spLandProposalForm"];
    ids.forEach(function (id) {
      var el = document.getElementById(id);
      if (el) bindForm(el);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initAllSilverpineForms);
  } else {
    initAllSilverpineForms();
  }
})();
