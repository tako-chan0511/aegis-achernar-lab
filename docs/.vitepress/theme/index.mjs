import DefaultTheme from 'vitepress/theme-without-fonts'
import ManagementOutlook from '../components/ManagementOutlook.vue'
import EvaluationOverview from '../components/EvaluationOverview.vue'
import PlanEvaluation from '../components/PlanEvaluation.vue'
import './evaluation.css'
export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('ManagementOutlook', ManagementOutlook)
    app.component('EvaluationOverview', EvaluationOverview)
    app.component('PlanEvaluation', PlanEvaluation)
  }
}
