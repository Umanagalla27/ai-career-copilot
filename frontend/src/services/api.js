export const analyze = async (file) => { 
  const fd = new FormData() 
  fd.append("file", file) 

  const res = await fetch("http://localhost:8000/analyze", {
    method: "POST",
    body: fd
  }) 
  return res.json() 
}

export const submitVoiceAnswer = async (text) => {
  const res = await fetch("http://localhost:8000/voice", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answer: text })
  })
  return res.json()
}
