import { Route, Routes } from 'react-router-dom'
import LocationPage from '../components/LocationPage'
import RequestDetailPage from '../components/requests/RequestDetailPage'
import RequestMessagesPage from '../components/requests/RequestMessagesPage'
import RequestReviewPage from '../components/requests/RequestReviewPage'
import RequestSectionLayout from '../components/requests/RequestSectionLayout'
import ClientLayout from '../layouts/ClientLayout'
import ProfessionalLayout from '../layouts/ProfessionalLayout'
import PublicLayout from '../layouts/PublicLayout'
import ClientDashboardPage from '../pages/client/ClientDashboardPage'
import ClientRequestsPage from '../pages/client/ClientRequestsPage'
import CreateProfilePage from '../pages/professional/CreateProfilePage'
import EditProfilePage from '../pages/professional/EditProfilePage'
import PortfolioPage from '../pages/professional/PortfolioPage'
import ProfessionalDashboardPage from '../pages/professional/ProfessionalDashboardPage'
import ProfessionalRequestsPage from '../pages/professional/ProfessionalRequestsPage'
import ProfessionalReviewsPage from '../pages/professional/ProfessionalReviewsPage'
import HomePage from '../pages/public/HomePage'
import LoginPage from '../pages/public/LoginPage'
import NotFoundPage from '../pages/public/NotFoundPage'
import ProfessionalDetailPage from '../pages/public/ProfessionalDetailPage'
import ProfessionalsPage from '../pages/public/ProfessionalsPage'
import RegisterPage from '../pages/public/RegisterPage'

function AppRouter() {
  return (
    <Routes>
      <Route element={<PublicLayout />}>
        <Route index element={<HomePage />} />
        <Route path="login" element={<LoginPage />} />
        <Route path="register" element={<RegisterPage />} />
        <Route path="professionals" element={<ProfessionalsPage />} />
        <Route
          path="professionals/:profileId"
          element={<ProfessionalDetailPage />}
        />
      </Route>

      <Route path="client" element={<ClientLayout />}>
        <Route path="dashboard" element={<ClientDashboardPage />} />
        <Route path="requests" element={<ClientRequestsPage />} />
        <Route
          path="requests/:id"
          element={
            <RequestSectionLayout
              basePath="/client/requests"
              showReviewTab
            />
          }
        >
          <Route index element={<RequestDetailPage />} />
          <Route path="messages" element={<RequestMessagesPage />} />
          <Route path="review" element={<RequestReviewPage />} />
        </Route>
        <Route path="location" element={<LocationPage />} />
      </Route>

      <Route path="professional" element={<ProfessionalLayout />}>
        <Route path="dashboard" element={<ProfessionalDashboardPage />} />
        <Route path="profile/create" element={<CreateProfilePage />} />
        <Route path="profile/edit" element={<EditProfilePage />} />
        <Route path="portfolio" element={<PortfolioPage />} />
        <Route path="requests" element={<ProfessionalRequestsPage />} />
        <Route
          path="requests/:id"
          element={
            <RequestSectionLayout basePath="/professional/requests" />
          }
        >
          <Route index element={<RequestDetailPage />} />
          <Route path="messages" element={<RequestMessagesPage />} />
        </Route>
        <Route path="reviews" element={<ProfessionalReviewsPage />} />
        <Route path="location" element={<LocationPage />} />
      </Route>

      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  )
}

export default AppRouter
