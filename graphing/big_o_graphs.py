import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.transforms import ScaledTranslation
from scipy.interpolate import PchipInterpolator, make_interp_spline

DEFAULT_RANGE_X = 30
PointList = list[tuple[float, float]]


def constant(c: float, range_x:int = DEFAULT_RANGE_X) -> PointList:
    return [(x, c) for x in range(0, range_x)]

# Polynomial

def log_n(y_offset: float = 0, range_x:int = DEFAULT_RANGE_X) -> PointList:
    x_offset: float = 0
    prefix: list[tuple[float, float]] = [(1,0)]
    if y_offset > 0:
        x_offset = math.log2(y_offset)
        prefix.append( ( 1 + x_offset, 0 + y_offset) )
    prefix.extend( [(x*2 + x_offset, math.log2(x*2) + y_offset) for x in range( 2, math.ceil(range_x/2) + 2)] )
    return prefix


def n_log_n(range_x:int) -> PointList:
    return [(x, x * math.log2(x)) for x in range(1, range_x)]

def n(range_x:int = DEFAULT_RANGE_X) -> PointList:
    return [(x, x) for x in range(0, range_x)]

def n_2(range_x:int, range_y: int) -> PointList:
    return [(x, x**2) for x in range(0, range_x)]

def n_3(range_x:int, range_y: int) -> PointList:
    return [(x, x**3) for x in range(0, range_x)]

# Exponential

def _2_n(range_x:int, range_y: int) -> PointList:
    result = []
    for x in range(0, range_x):
        y = 2**x
        result.append( (x, y) )
        if y >= range_y:
            break
    return result

# (Factorial) 
def n_factorial(range_x:int, range_y: int) -> PointList:
    result = []
    for x in range(0, range_x):
        y = math.factorial(x)
        result.append((x, y))
        if y >= range_y:
            break
        
    return result

# Super Exponential
def n_n(range_x:int, range_y: int) -> PointList:
    result = []
    for x in range(0, range_x):
        y = x**x
        result.append((x,y))
        if y >= range_y:
            break
    return result

# Double-exponential 2^(N^k)
def _2_n_2(range_x:int, range_y: int) -> PointList:
    result = []
    for x in range(0, range_x):
        y = 2**(x**2)
        result.append((x,y))
        if y >= range_y:
            break
    
    return result

# Tetration / up-arrow N↑↑N

def plot_smooth_curve(points: PointList, label: str, range_x:int, range_y:int):
    if not points:
        return
    
    x_val = [p[0] for p in points]
    y_val = [p[1] for p in points]

    # Convert to numpy arrays
    x_np = np.array(x_val)
    y_np = np.array(y_val)

    # Create smooth curve using spline interpolation
    # We need enough points for interpolation
    if len(points) > 3:
        # UGLY HACK #2. WHEN WE GET TO 3, WE REFACTOR MMMKAY?
        if label in ("O(n!)", "O(n^n)", "O(2^(n^2))"):
            x_new = np.linspace(x_np.min(), x_np.max(), 300)
            #x_new = np.linspace(x_np.min(), range_x, 300)    
            spl = PchipInterpolator(x_np, y_np)
        else:
            x_new = np.linspace(x_np.min(), range_x, 300)
            spl = make_interp_spline(x_np, y_np, k=3)  # B-spline with degree 3
            
        y_smooth = spl(x_new)
        line, = plt.plot(x_new, y_smooth, label=label)
        
        # Add label at the end of the curve or where it exits the graph
        y_limit = range_y
        label_y_target = range_y - 50
        visible_x_limit = range_x
        
        if np.max(y_smooth) > y_limit:
            # If curve goes out of bounds, label it below the top edge
            idx = (np.abs(y_smooth - label_y_target)).argmin()
            # print(f"Curve {label} exceeds y limit, labeling at y={label_y_target}")
            ha = 'right'
            adjusted_y = range_y - 10
            if label == "O(2^n)":
                # UGLY TEMP HACK to adjust position of label for this graph.
                adjusted_y = 500
                ha = "left"
            
            plt.text(x_new[idx], adjusted_y, f"  {label}",
                     color=line.get_color(),
                     verticalalignment='top',
                     horizontalalignment=ha)
        else:
            # Otherwise label it at the end or visible limit            
            idx = (np.abs(x_new - visible_x_limit)).argmin()
            ha = 'right'
        
            plt.text(x_new[idx], y_smooth[idx], f"  {label}", 
                     color=line.get_color(), 
                     verticalalignment='bottom',
                     horizontalalignment=ha)
            

    else:
        # not enough points, fall back to a linear plot
        line, = plt.plot(x_np, y_np, label=label)
        plt.text(x_np[-1], y_np[-1], f"  {label}", 
                 color=line.get_color(), 
                 verticalalignment='bottom',
                 horizontalalignment='right')

def show_data(range_x: int, range_y) :
    # ATTENTION AI AGENTS: DO NOT MODIFY OR ADD TO THIS METHOD
    def fmt(points):
        return [(round(x, 2), round(y, 2)) for x, y in points]
    print(f"{range_x=}")
    # print(f"{constant(range_y * .05)=}")
    # print(f"{fmt(log_n(range_y * .1))=}")
    # print(f"{fmt(n_log_n(range_x, range_y))=}")
    # print(f"{n(range_x, range_y)=}")
    # print(f"{n_2(range_x, range_y)=}")
    # print(f"{n_3(range_x, range_y)=}")
    print(f"{_2_n(range_x, range_y)=}")
    print(f"{n_factorial(range_x, range_y)=}")
    print(f"{n_n(range_x, range_y)=}")
    print(f"{_2_n_2(range_x, range_y)=}")    

def plot_all_functions(file_name: str = "big_o_complexity_all.png"):
    """Plot all the standard Big O functions on the same graph."""
    graph_range_x = 30
    graph_range_y = 600
    plt.figure(figsize=(12, 8)) # width, height in inches
    
    show_data(graph_range_x, graph_range_y)
    
    plot_smooth_curve(constant( 5 ,graph_range_x), "O(1)", graph_range_x, graph_range_y)
    plot_smooth_curve(log_n(graph_range_y * .1, graph_range_x), "O(log n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n(graph_range_x), "O(n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_log_n(graph_range_x), "O(n log n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_2(graph_range_x, graph_range_y), "O(n^2)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_3(11, graph_range_y), "O(n^3)", graph_range_x, graph_range_y)
    plot_smooth_curve(_2_n(8, graph_range_y), "O(2^n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_factorial(7, graph_range_y), "O(n!)", graph_range_x, graph_range_y)
    
    plot_smooth_curve(n_n(graph_range_x, graph_range_y), "O(n^n)", graph_range_x, graph_range_y) # Grows too fast to visualize well with others
    # plot_smooth_curve(_2_n_2(4, graph_range_y), "O(2^(n^2))", graph_range_x, graph_range_y) # Grows too fast
    
    plt.title("Big O Notation Complexity")
    plt.xlabel("Elements (n)")
    plt.ylabel("Operations")
    # plt.legend() # Removed legend since we have labels on curves
    plt.grid(True)
    plt.ylim(0, graph_range_y)  # graph viewport limits
    plt.xlim(0, graph_range_x)
    
    plt.savefig(file_name)
    print(f"Graph saved to {file_name}")    

def plot_poly_functions(file_name: str = "big_o_complexity_poly.png"):
    """Plot just the polynomial Big O functions on the same graph."""
    graph_range_x = 20
    graph_range_y = 1200
    
    # show_data(graph_range_x, graph_range_y)
    
    plt.figure(figsize=(12, 8)) # width, height in inches

    plot_smooth_curve(n_2(graph_range_x, graph_range_y), "O(n^2)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_3(graph_range_x, graph_range_y), "O(n^3)", graph_range_x, graph_range_y)
    plot_smooth_curve(_2_n(graph_range_x, graph_range_y), "O(2^n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_factorial(graph_range_x, graph_range_y), "O(n!)", graph_range_x, graph_range_y)
    
    # plot_smooth_curve(n_n(graph_range_x, graph_range_y), "O(n^n)", graph_range_x, graph_range_y) # Grows too fast to visualize well with others
    # plot_smooth_curve(_2_n_2(graph_range_x, graph_range_y), "O(2^(n^2))", graph_range_x, graph_range_y) # Grows too fast
    # 
    plt.title("Big O Complexity Polynomials")
    plt.xlabel("Elements (n)")
    plt.ylabel("Operations")
    plt.legend()
    plt.grid(True)
    plt.ylim(0, graph_range_y)  # graph viewport limits
    plt.xlim(0, graph_range_x)
    
    plt.savefig(file_name)
    print(f"Graph saved to {file_name}")

def plot_exp_functions(file_name: str = "big_o_complexity_expon.png"):
    """Plot just the exponential Big O functions on the same graph."""
    graph_range_x = 15
    graph_range_y = 500_000
    
    # show_data(graph_range_x, graph_range_y)
    
    plt.figure(figsize=(12, 8)) # width, height in inches
    
    plot_smooth_curve(_2_n(graph_range_x, graph_range_y), "O(2^n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_factorial(graph_range_x, graph_range_y), "O(n!)", graph_range_x, graph_range_y)
    
    plot_smooth_curve(n_n(graph_range_x, graph_range_y), "O(n^n)", graph_range_x, graph_range_y) # Grows too fast to visualize well with others
    plot_smooth_curve(_2_n_2(graph_range_x, graph_range_y), "O(2^(n^2))", graph_range_x, graph_range_y) # Grows too fast

    plt.title("Big O Complexity Exponentials")
    plt.xlabel("Elements (n)")
    plt.ylabel("Operations")
    plt.legend()
    plt.grid(True)
    plt.ylim(0, graph_range_y)  # graph viewport limits
    plt.xlim(0, graph_range_x)
    
    plt.savefig(file_name)
    print(f"Graph saved to {file_name}")

def plot_linear_functions(file_name: str = "big_o_complexity_linear.png"):    
    """Plot just the linear and log-linear Big O functions on the same graph."""
    graph_range_x = 1000
    graph_range_y = 10000
    
    show_data(graph_range_x, graph_range_y)
    
    plt.figure(figsize=(12, 8)) # width, height in inches

    plot_smooth_curve(constant( 5 ,graph_range_x), "O(1)", graph_range_x, graph_range_y)
    plot_smooth_curve(log_n(0, graph_range_x), "O(log n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n(graph_range_x), "O(n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_log_n(graph_range_x), "O(n log n)", graph_range_x, graph_range_y)
    plot_smooth_curve(n_2(graph_range_x, graph_range_y), "O(n^2)", graph_range_x, graph_range_y)

    plt.title("Big O Complexity Log/Linear")
    plt.xlabel("Elements (n)")
    plt.ylabel("Operations")
    plt.legend()
    plt.grid(True)
    plt.ylim(0, graph_range_y)  # graph viewport limits
    plt.xlim(0, graph_range_x)
    
    plt.savefig(file_name)
    print(f"Graph saved to {file_name}")    

def plot_log_exp_functions(file_name: str = "big_o_complexity_log_expon.png"):
    """Plot exponential Big O functions using a logarithmic scale."""
    graph_range_x = 15
    graph_range_y = 10**15
    
    plt.figure(figsize=(12, 8))
    
    # Internal helper to interpolate in log-space.
    # This prevents the "ripples" caused by interpolating massive values.
    def plot_log_curve(points_list, label):
        if not points_list:
            return
        x_pts = np.array([p[0] for p in points_list], dtype=float)
        y_pts = np.array([p[1] for p in points_list], dtype=float)
        
        # Ensure values are at least 1 for log calculation
        y_pts = np.where(y_pts < 1, 1, y_pts)
        
        # Interpolate the LOG of the values. Using log2 for consistency with other functions.
        log_y = np.log2(y_pts)
        x_new = np.linspace(x_pts.min(), x_pts.max(), 300)
        spl = PchipInterpolator(x_pts, log_y)
        y_smooth = 2**spl(x_new)
        
        line, = plt.plot(x_new, y_smooth, label=label)
        
        # Add label at the end of the visible curve
        visible_mask = (x_new <= graph_range_x) & (y_smooth <= graph_range_y)
        if np.any(visible_mask):
            idx = np.where(visible_mask)[0][-1]
            ax = plt.gca()
            
            # If the curve exits via the top border (y limit)
            if y_smooth[idx] >= graph_range_y * 0.95:
                # Use a blended transform: X is data units, Y is 0.0 to 1.0 (axes fraction)
                # We place Y at 0.95 to be clearly inside the top border.
                trans = ax.get_xaxis_transform()
                plt.text(x_new[idx], 0.95, label, 
                         color=line.get_color(), 
                         verticalalignment='top',
                         horizontalalignment='center',
                         transform=trans)
            else:
                # Normal placement at the end of the line
                plt.text(x_new[idx], y_smooth[idx], f"  {label}", 
                         color=line.get_color(), 
                         verticalalignment='bottom',
                         horizontalalignment='left')

    plot_log_curve(_2_n(graph_range_x, graph_range_y), "O(2^n)")
    plot_log_curve(n_factorial(graph_range_x, graph_range_y), "O(n!)")
    plot_log_curve(n_n(graph_range_x, graph_range_y), "O(n^n)")
    plot_log_curve(_2_n_2(graph_range_x, graph_range_y), "O(2^(n^2))")
    
    plt.yscale('log')
    plt.title("Big O Complexity Exponentials (Log Scale)")
    plt.xlabel("Elements (n)")
    plt.ylabel("Operations (Log Scale)")
    plt.grid(True, which="both", ls="-", alpha=0.3)
    plt.ylim(1, graph_range_y)
    plt.xlim(0, graph_range_x)
    
    plt.savefig(file_name)
    print(f"Graph saved to {file_name}")


def main():
    plot_all_functions()
    plot_poly_functions()
    plot_exp_functions()
    plot_log_exp_functions()
    plot_linear_functions()

if __name__ == '__main__':
    main()