// -------------------------------------------
// SOS button  (pop-up + GPS + DB save)
// -------------------------------------------
document.getElementById("sosBtn").addEventListener("click", () => {
  if (!navigator.geolocation) {
    alert("🚨 SOS Alert Sent!\n(Location access denied)");
    sendSOS("Location blocked");
    return;
  }
  navigator.geolocation.getCurrentPosition(
    pos => {
      const { latitude, longitude } = pos.coords;
      const loc = `Lat:${latitude.toFixed(5)}, Lng:${longitude.toFixed(5)}`;
      alert("🚨 SOS Alert Sent!\n" + loc);
      sendSOS(loc);
    },
    err => {
      alert("🚨 SOS Alert Sent!\n(Location blocked)");
      sendSOS("Location blocked");
    }
  );
});

function sendSOS(locString) {
  fetch("/report", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      name: "Anonymous",
      phone: "N/A",
      location: locString,
      issue: "SOS Alert"
    })
  });
}

// -------------------------------------------
// Report form  (pop-up + DB save)
// -------------------------------------------
document.getElementById("reportForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const data = {
    name: document.getElementById("name").value,
    phone: document.getElementById("phone").value,
    location: document.getElementById("location").value,
    issue: document.getElementById("issue").value
  };
  await fetch("/report", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  alert("Report submitted successfully!");
  e.target.reset();
});