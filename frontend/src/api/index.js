import axios from 'axios'

const request = axios.create({
  baseURL: 'http://127.0.0.1:5000',
  withCredentials: true
})

export const login = (data) => request.post('/login', data)
export const register = (data) => request.post('/register', data)

export const getVideos = () => request.get('/normal_video')
export const refreshVideos = () => request.get('/refresh_video')

export const likeVideo = (video_id) =>
  request.post('/like_video', { video_id })

export const watchVideo = (video_id) =>
  request.post('/watch_video', { video_id })

export const getRecommend = () => request.get('/recommend_video')

export const comment = (data) =>
  request.post('/comment', data)

export const updatePassword = (data) =>
  request.post('/update_password', data)