<template>
  <div>
    <h2>管理员后台</h2>

    <input v-model="userId" placeholder="输入用户ID" />
    <button @click="load">查询用户喜好</button>

    <div v-if="tags.length">
      <h3>用户喜欢的标签：</h3>
      <ul>
        <li v-for="t in tags" :key="t.tags">
          {{ t.tags }} （{{ t.cnt }} 次）
        </li>
      </ul>
    </div>

    <hr />

    <h3>所有视频</h3>
    <div v-for="v in videos" :key="v.id">
      {{ v.title }} - {{ v.tags }}
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const userId = ref('')
const tags = ref([])
const videos = ref([])

const load = async () => {
  const res = await axios.get(
    `http://127.0.0.1:5000/admin/user_tags?user_id=${userId.value}`
  )
  tags.value = res.data

  const v = await axios.get('http://127.0.0.1:5000/videos')
  videos.value = v.data
}
</script>