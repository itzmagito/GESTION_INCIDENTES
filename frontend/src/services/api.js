import axios from 'axios'

const API_URL = 'http://localhost:8000/analyze-ticket'

export async function analyzeTicket(payload){
  const { data } = await axios.post(API_URL, payload)
  return data
}
