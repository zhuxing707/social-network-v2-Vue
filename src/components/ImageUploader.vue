<template>
  <div>
    <div
      class="upload-zone"
      :class="{ 'has-image': preview }"
      @click="triggerInput"
      @dragover.prevent
      @drop.prevent="onDrop"
    >
    
      <input ref="fileInput" type="file" accept="image/jpeg,image/png,image/gif,image/webp" style="display:none;" @change="onFile" />
      
      <div v-if="preview" class="preview-wrap">
        <el-image :src="preview" fit="contain" style="max-height:260px;border-radius:8px;" />
        <div style="margin-top:8px;">
          <el-button size="small" type="danger" plain @click.stop="removeImage">移除图片</el-button>
        </div>
      </div>
      <div v-else class="upload-placeholder">
        <div class="upload-icon">📷</div>
        <div class="upload-text">{{ placeholder }}</div>
        <div class="upload-hint">支持 JPG / PNG / GIF / WebP</div>
      </div>
    </div>
    <div v-if="error" class="upload-error">{{ error }}</div>
  </div>
</template>

<script>
export default {
  name: 'ImageUploader',
  props: { modelValue: { type: String, default: '' }, placeholder: { type: String, default: '点击选择图片' }, maxSizeMB: { type: Number, default: 2 } },
  emits: ['update:modelValue', 'change'],
  data() { return { preview: this.modelValue || '', error: '' } },
  watch: { modelValue(val) { if (val !== this.preview) this.preview = val || '' } },
  methods: {
    triggerInput() { this.$refs.fileInput?.click() },
    onFile(e) {
      const file = e.target.files[0]
      if (!file) return
      if (!file.type.match(/^image\/(jpeg|png|gif|webp)$/)) { this.error = '仅支持JPG/PNG/GIF/WebP格式'; return }
      if (file.size > this.maxSizeMB * 1024 * 1024) { this.error = '图片超出大小限制 (' + this.maxSizeMB + 'MB)'; return }
      this.error = ''
      const reader = new FileReader()
      reader.onload = ev => {
        const url = ev.target.result
        this.preview = url
        this.$emit('update:modelValue', url)
        this.$emit('change', url)
      }
      reader.readAsDataURL(file)
      this.$refs.fileInput.value = ''
    },
    onDrop(e) {
      const file = e.dataTransfer.files[0]
      if (file) { this.$refs.fileInput.files = e.dataTransfer.files; this.onFile({ target: { files: [file] } }) }
    },
    removeImage() { this.preview = ''; this.$emit('update:modelValue', ''); this.$emit('change', '') }
  }
}
</script>

<style scoped>
.upload-zone {
  border: 2px dashed var(--el-border-color);
  border-radius: 10px;
  padding: 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.25s ease;
  background: #fafafa;
}
.upload-zone:hover {
  border-color: var(--el-color-primary);
  background: var(--el-color-primary-light-9);
  transform: translateY(-1px);
}
.upload-zone.has-image {
  border-style: solid;
  background: #fff;
}
.preview-wrap { padding: 4px; }
.upload-placeholder {
  color: var(--el-text-color-secondary);
}
.upload-icon { font-size: 2.2rem; margin-bottom: 8px; }
.upload-text { font-weight: 500; font-size: 0.95rem; }
.upload-hint { font-size: 0.8rem; margin-top: 4px; color: var(--el-text-color-placeholder); }
.upload-error { color: var(--el-color-danger); font-size: 0.85rem; margin-top: 6px; }
</style>
