// JSON transport for the GitHub Pages interface.
function doPost(e) {
  let response;
  try {
    const request = JSON.parse(e.postData.contents);
    const args = Array.isArray(request.args) ? request.args : [];
    let result;
    switch (request.method) {
      case 'bootstrap': result = bootstrap(); break;
      case 'report': result = report(args[0], args[1], args[2], args[3]); break;
      case 'getRecord': result = getRecord(args[0], args[1]); break;
      case 'saveRecord': result = saveRecord(args[0], args[1]); break;
      case 'getStaffNames': result = getStaffNames(); break;
      case 'addStaffName': result = addStaffName(args[0], args[1]); break;
      default: throw new Error('ไม่พบคำสั่งที่เลือก');
    }
    response = {ok:true, result:result};
  } catch (err) {
    response = {ok:false, error:String(err.message || err)};
  }
  return ContentService.createTextOutput(JSON.stringify(response))
    .setMimeType(ContentService.MimeType.JSON);
}
