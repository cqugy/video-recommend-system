<template>
  <div style="padding: 20px">
    <h2>全部视频</h2>

    <el-button @click="refresh">刷新视频</el-button>
    <el-button @click="$router.push('/recommend')">猜你想看</el-button>
    <el-button @click="$router.push('/user')">个人中心</el-button>

    <div v-for="v in videos" :key="v.id" style="margin: 20px 0">
      <h3>{{ v.title }}</h3>

      <video
        :src="v.video_url"
        controls
        width="400"
        @play="watch(v.id)"
      ></video>

      <p>标签：{{ v.tags }}</p>
      <p>点赞：{{ v.like_count }}</p>

      <el-button @click="like(v.id)">点赞</el-button>

      <!-- 评论 -->
      <div style="margin-top:10px">
        <el-input v-model="commentText[v.id]" placeholder="输入评论" />
        <el-button @click="sendComment(v.id)">发送</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import {
  getVideos,
  refreshVideos,
  likeVideo,
  watchVideo,
  comment
} from '../api'

const videos = ref([])
const commentText = ref({})

onMounted(load)

async function load() {
  const res = await getVideos()
  videos.value = res.data
}

async function refresh() {
  const res = await refreshVideos()
  videos.value = res.data.data
}

async function like(id) {
  await likeVideo(id)
  alert('点赞成功')
}

function watch(id) {
  watchVideo(id)
}

async function sendComment(id) {
  await comment({
    video_id: id,
    content: commentText.value[id]
  })
  alert('评论成功')
}
</script>