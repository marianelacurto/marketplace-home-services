import { NavLink, Outlet, useParams } from 'react-router-dom'

function tabClass({ isActive }) {
  return isActive ? 'nav-link active' : 'nav-link'
}

function RequestSectionLayout({ basePath, showReviewTab = false }) {
  const { id } = useParams()
  const requestBase = `${basePath}/${id}`

  return (
    <div>
      <h1 className="h4 mb-3">Solicitud #{id}</h1>

      <ul className="nav nav-tabs mb-3">
        <li className="nav-item">
          <NavLink end to={requestBase} className={tabClass}>
            Detalle
          </NavLink>
        </li>
        <li className="nav-item">
          <NavLink to={`${requestBase}/messages`} className={tabClass}>
            Mensajes
          </NavLink>
        </li>
        {showReviewTab ? (
          <li className="nav-item">
            <NavLink to={`${requestBase}/review`} className={tabClass}>
              Reseña
            </NavLink>
          </li>
        ) : null}
      </ul>

      <Outlet />
    </div>
  )
}

export default RequestSectionLayout
