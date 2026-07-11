import { createStore } from 'vuex'
import auth from './auth'
import posts from './posts'
import friends from './friends'
import notifications from './notifications'
import users from './users'

export default createStore({
  modules: {
    auth,
    posts,
    friends,
    notifications,
    users
  }
})
